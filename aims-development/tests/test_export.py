"""Tests of the export of the AIMS to an HTML file (scripts/export.py).

Small scripts replace Pandoc and mermaidx, so that the tests run without them: the replacement of
Pandoc returns its input, i.e. the documents of these tests contain HTML. Only RealToolsTest needs
the real tools.
"""

import base64
import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

import export
from tests.aims_documents import REPO_DIR

PANDOC = """\
import sys
if sys.argv[1:] != ["-f", "gfm", "-t", "html5"]:
    sys.exit("unexpected arguments")
text = sys.stdin.buffer.read()
if b"unreadable" in text:
    sys.exit("cannot be converted")
sys.stdout.buffer.write(text)
"""
MERMAIDX = """\
import sys
if sys.argv[1:] != ["-i", "-", "-f", "svg"]:
    sys.exit("unexpected arguments")
source = sys.stdin.buffer.read().decode("utf-8")
if "broken" in source:
    raise RuntimeError("Mermaid rendering failed: Error: Parse error on line 2")
sys.stdout.buffer.write(f"<svg>{source}</svg>".encode("utf-8"))
"""
DIAGRAM = '<pre class="mermaid"><code>A --&gt; Prüfung</code></pre>\n'


class Page(HTMLParser):
    """The parts of an exported file that the tests check."""

    def __init__(self, html):
        super().__init__()
        self.tags, self.ids, self.links, self.sources = Counter(), [], [], []
        self.loading = []  # attributes and elements that load something
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1
        for name, value in attrs:
            if name == "id":
                self.ids.append(value)
            elif tag == "a" and name == "href":
                self.links.append(value)
            elif name == "src" and value.startswith("data:"):
                self.sources.append(value)
            elif name in ("src", "srcset", "href", "data", "poster", "background", "action"):
                self.loading.append((tag, name, value))
            elif name.startswith("on") or (name == "style" and "url(" in value):
                self.loading.append((tag, name, value))
        if tag in ("script", "iframe", "object", "embed", "link"):
            self.loading.append((tag,))

    def dead_links(self):
        return [link for link in self.links if link.startswith("#") and link[1:] not in self.ids]


class ExportTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name).resolve()
        self.aims = self.dir / "aims"
        self.aims.mkdir()
        self.output = self.aims / "export" / "aims.html"
        self.tools = {}
        for name, source in (("pandoc", PANDOC), ("mermaidx", MERMAIDX)):
            (self.dir / f"{name}.py").write_text(source, encoding="utf-8")
            self.tools[name] = (sys.executable, str(self.dir / f"{name}.py"))
        self.write("AGENTS.md", "", organization="Smith & Sons")
        self.write("iso42001-map.md", "<h1>Map</h1>\n", id="MAP-0001", title="Map")

    def write(self, path, body, **meta):
        file = self.aims / path
        file.parent.mkdir(parents=True, exist_ok=True)
        lines = "".join(f"{key}: {value}\n" for key, value in meta.items())
        file.write_text(f"---\n{lines}---\n{body}", encoding="utf-8")
        return str(file)

    def git(self, *args):
        config = ("-c", "user.name=Test", "-c", "user.email=test@example.com")
        # S603, S607: a fixed command without a shell; git is found via PATH on purpose.
        result = subprocess.run(  # noqa: S603
            ["git", *config, *args],  # noqa: S607
            cwd=self.aims,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def commit(self):
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "First")

    def run_export(self, *args, **tools):
        """Return the exit code and the standard error output."""
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            try:
                code = export.main(list(args), self.aims, **(self.tools | tools))
            except SystemExit as error:
                code = error.code
        return code, err.getvalue()

    def exported(self, *args):
        """Commit the documents if necessary, export ARGS and return the HTML file."""
        if not (self.aims / ".git").exists():
            self.commit()
        self.assertEqual(self.run_export(*args), (0, ""))
        return self.output.read_text(encoding="utf-8")

    def order(self, html):
        """Return the IDs of the exported documents in their order."""
        return re.findall(r"<tr><th>id</th><td>([^<]*)</td></tr>", html)

    def assertError(self, message, *args, **tools):
        """The export fails with MESSAGE and leaves the existing file unchanged."""
        if not (self.aims / ".git").exists():
            self.commit()
        self.output.parent.mkdir(exist_ok=True)
        self.output.write_text("old", encoding="utf-8")
        code, err = self.run_export(*args, **tools)
        self.assertEqual(code, 2)
        self.assertIn(message, err)
        self.assertEqual(self.output.read_text(encoding="utf-8"), "old")
        self.assertEqual(list(self.output.parent.iterdir()), [self.output])

    def test_exports_the_whole_aims_in_a_fixed_order(self):
        system = "registers/ai-systems/AIS-0001-chat"
        for path, name in (
            ("reports/reviews.md", "REP-0001"),
            (f"{system}/impact-assessments/IMP-0001-chat.md", "IMP-0001"),
            (f"{system}/AIS-0001-chat.md", "AIS-0001"),
            ("processes/risks/risks.md", "PROC-0001"),
            ("policy/roles.md", "POL-0002"),
            ("policy/ai-policy.md", "POL-0004"),
            ("issues/ISSUE-0001-x.md", "ISSUE-0001"),
            ("templates/registers/risk.md", "RISK-0000"),
        ):
            self.write(path, "<h1>Title</h1>\n", id=name)
        expected = ["MAP-0001", "POL-0004", "POL-0002", "PROC-0001", "AIS-0001", "IMP-0001"]
        self.assertEqual(self.order(self.exported("--all")), [*expected, "REP-0001"])

    def test_exports_only_the_named_documents_in_the_given_order(self):
        a = self.write("policy/a.md", "", id="A")
        b = self.write("policy/b.md", "", id="B")
        self.assertEqual(self.order(self.exported(b, a, b)), ["B", "A"])

    def test_withdrawn_documents(self):
        old = self.write("policy/old.md", "", id="OLD", status="withdrawn")
        self.write("policy/new.md", '<a href="old.md">old</a>', id="NEW", status="active")
        html = self.exported("--all")
        self.assertEqual(self.order(html), ["MAP-0001", "NEW"])
        self.assertEqual(Page(html).dead_links(), [])
        self.assertEqual(
            self.order(self.exported("--all", "--withdrawn")), ["MAP-0001", "NEW", "OLD"]
        )
        self.assertEqual(self.order(self.exported(old)), ["OLD"])

    def test_start_of_the_file(self):
        self.write("policy/a.md", "", id="A", title="Policy A")
        self.write("policy/b.md", "", id="B", title="Policy B")
        html = self.exported("--all")
        self.assertIn("<title>AI management system of Smith &amp; Sons</title>", html)
        self.assertIn(date.today().isoformat(), html)
        self.assertIn(self.git("log", "-1", "--format=%h"), html)
        self.assertIn("Copy for information only", html)
        self.assertIn("Only the main branch", html)
        self.assertNotIn("Not committed", html)

        self.write("policy/b.md", "changed", id="B", title="Policy B")
        self.write("policy/c.md", "new", id="C")
        self.write("AGENTS.md", "changed", organization="Smith & Sons")
        note = re.search("Not committed.*", self.exported("--all"))[0]
        self.assertIn(": policy/b.md, policy/c.md.", note)
        self.assertNotIn("Not committed", self.exported(str(self.aims / "policy" / "a.md")))

    def test_table_of_contents(self):
        body = '<h1 id="t">T</h1>\n<h2 id="one">1. <em>One</em> &amp; more</h2>\n'
        self.write("policy/a.md", body, id="A", title="Policy A")
        self.write("registers/risks/r.md", body, id="R", title="Risk R")
        html = self.exported("--all")
        contents = html.partition("<h2>Contents</h2>")[2].partition("<section")[0]
        self.assertIn('<a href="#doc2">Policy A (A)</a>', contents)
        self.assertIn('<a href="#doc2-one">1. One &amp; more</a>', contents)
        self.assertIn('<a href="#doc3">Risk R (R)</a>', contents)
        self.assertNotIn("#doc3-one", contents)

    def test_meta_information_follows_the_title(self):
        meta = {"id": "A", "approvers": "[AI Officer, Top management]", "reviewed": ""}
        path = self.write("policy/a.md", "<h1>Title</h1>\n<p>Text</p>\n", **meta)
        html = self.exported(path)
        self.assertIn("<tr><th>approvers</th><td>AI Officer, Top management</td></tr>", html)
        self.assertIn("<tr><th>reviewed</th><td></td></tr>", html)
        table = html.index('<table class="meta">')
        self.assertLess(html.index("<h1>Title</h1>"), table)
        self.assertLess(table, html.index("<p>Text</p>"))

    def test_links_between_documents(self):
        heading = '<h2 id="scope">Scope</h2>\n'
        links = (
            '<a href="#scope">own</a> <a href="../processes/x/b.md#scope">other</a> '
            '<a href="../processes/x/b.md">start</a> <a href="../processes/x/b.md#gone">gone</a> '
            '<a href="https://example.org/?a=1&amp;b=2">web</a>'
        )
        self.write("policy/a.md", heading + links, id="A")
        self.write("processes/x/b.md", heading + '<a href="../../policy/a.md#scope">a</a>', id="B")
        html = self.exported("--all")
        for link in (
            '<a href="#doc2-scope">own</a>',
            '<a href="#doc3-scope">other</a>',
            '<a href="#doc3">start</a>',
            '<a href="#doc3">gone</a>',
            '<a href="#doc2-scope">a</a>',
            '<a href="https://example.org/?a=1&amp;b=2">web</a>',
        ):
            self.assertIn(link, html)
        page = Page(html)
        self.assertEqual(page.dead_links(), [])
        self.assertEqual(len(page.ids), len(set(page.ids)))

    def test_links_to_other_files_become_text(self):
        links = (
            '<p><a href="../scripts/x.py"><code>x.py</code></a> <a href="../issues/">issues</a> '
            '<a href="b.md#s">B</a> <a href="javascript:alert(1)">js</a></p>'
        )
        path = self.write("policy/a.md", links, id="A")
        self.write("policy/b.md", "", id="B")
        self.assertIn("<p><code>x.py</code> issues B js</p>", self.exported(path))

    def test_loads_nothing_from_the_internet(self):
        body = (
            '<p><img src="https://example.org/x.png" alt="Logo" /></p>'
            '<script src="https://example.org/a.js">let a = "<b>";</script>'
            "<style>@import url(https://example.org/a.css);</style>"
            '<iframe src="https://example.org/"></iframe>'
            '<b style="background: url(https://example.org/y.png)" onclick="x()">bold</b>'
            '<img src="https://example.org/z.png" /><img src="missing.png" alt="none" />'
        )
        html = self.exported(self.write("policy/a.md", body, id="A"))
        self.assertIn('<p><a href="https://example.org/x.png">Logo</a></p>', html)
        self.assertIn('<a href="https://example.org/z.png">https://example.org/z.png</a>', html)
        self.assertIn("<b>bold</b>", html)
        for text in ("a.js", "let a", "a.css", "y.png"):
            self.assertNotIn(text, html)
        self.assertEqual(Page(html).loading, [])

    def test_embeds_diagrams_and_pictures(self):
        (self.aims / "policy").mkdir()
        (self.aims / "policy" / "p.png").write_bytes(b"picture")
        path = self.write("policy/a.md", f'{DIAGRAM}<img src="p.png" alt="P" />', id="A")
        sources = Page(self.exported(path)).sources
        contents = [base64.b64decode(source.partition(",")[2]) for source in sources]
        self.assertEqual(contents, ["<svg>A --> Prüfung</svg>".encode(), b"picture"])
        self.assertTrue(sources[0].startswith("data:image/svg+xml;"))

    def test_every_document_starts_on_a_new_page(self):
        html = self.exported("--all")
        style = html.partition("@media print {")[2].partition("</style>")[0]
        self.assertRegex(style, r"\.document \{[^}]*break-before: page")
        self.assertIn('<section class="document" id="doc1">', html)

    def test_output_option(self):
        self.commit()
        file = self.dir / "new" / "x.html"
        self.assertEqual(self.run_export("--all", "-o", str(file)), (0, ""))
        self.assertIn("Map", file.read_text(encoding="utf-8"))
        self.assertFalse(self.output.exists())

    def test_usage_errors(self):
        path = self.write("policy/a.md", "", id="A")
        self.assertError("name the documents")
        self.assertError("name the documents", "--all", path)
        self.assertError("--withdrawn needs --all", "--withdrawn", path)
        self.assertError("must end with .html", path, "-o", path)

    def test_missing_tools(self):
        plain = self.write("policy/a.md", "", id="A")
        diagram = self.write("policy/b.md", DIAGRAM, id="B")
        missing = str(self.dir / "missing")
        self.assertError("missing is missing. Install it", plain, pandoc=(missing,))
        self.assertError("missing is missing. Install it", diagram, mermaidx=(missing,))
        self.assertEqual(self.run_export(plain, mermaidx=(missing,)), (0, ""))
        for tool in ("pandoc", "mermaidx"):
            self.assertIn(f"install {tool}", export.INSTALL[tool])

    def test_errors_of_the_tools(self):
        path = self.write("policy/a.md", DIAGRAM.replace("A", "broken"), id="A")
        self.assertError("policy/a.md: ", path)
        self.assertError("Error: Parse error on line 2", path)
        path = self.write("policy/b.md", "unreadable", id="B")
        self.assertError("cannot be converted", path)

    def test_wrong_documents(self):
        self.assertError("gone.md does not exist", str(self.aims / "policy" / "gone.md"))
        issue = self.write("issues/ISSUE-0001-x.md", "", id="ISSUE-0001")
        self.assertError("cannot be exported", issue)
        outside = self.dir / "outside.md"
        outside.write_text("x", encoding="utf-8")
        self.assertError("cannot be exported", str(outside))
        self.write("policy/a.md", "", id="A")
        (self.aims / "policy" / "a.md").write_text("# No front matter\n", encoding="utf-8")
        self.assertError("missing front matter", "--all")

    def test_missing_organization_and_missing_commit(self):
        self.write("AGENTS.md", "")
        self.assertError("'organization' is missing", "--all")
        self.write("AGENTS.md", "", organization="X")
        shutil.rmtree(self.aims / ".git", ignore_errors=os.name == "nt")
        if not (self.aims / ".git").exists():
            self.git("init", "-q")
            self.assertError("Git reports an error", "--all")


class RealToolsTest(unittest.TestCase):
    @unittest.skipUnless(
        shutil.which("pandoc") and shutil.which("mermaidx"), "needs Pandoc and mermaidx"
    )
    def test_exports_this_aims(self):
        with tempfile.TemporaryDirectory() as tmp:
            output, err = Path(tmp) / "aims.html", io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                code = export.main(["--all", "--withdrawn", "-o", str(output)])
            self.assertEqual((code, err.getvalue()), (0, ""))
            html = output.read_text(encoding="utf-8")
        page = Page(html)
        self.assertEqual(page.dead_links(), [])
        self.assertEqual([i for i, count in Counter(page.ids).items() if count > 1], [])
        self.assertEqual(page.loading, [])
        self.assertEqual(html.count('<table class="meta">'), len(export.exportable(REPO_DIR)))
        diagrams = sum(
            (REPO_DIR / path).read_text(encoding="utf-8").count("\n```mermaid\n")
            for path in export.exportable(REPO_DIR)
        )
        self.assertEqual(len(page.sources), diagrams)
        self.assertIn("5. Review and approval", html)


if __name__ == "__main__":
    unittest.main()
