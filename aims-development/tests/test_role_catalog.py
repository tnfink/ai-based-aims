"""Tests of the role catalog of the AIMS (aims-development/doc/architecture.md, topic 3)."""

import re
import unittest

from frontmatter import parse
from registers import ORGANIZATION_ROLES
from tests.aims_documents import REPO_DIR, aims_documents

CATALOG = REPO_DIR / "policy" / "roles.md"
ROLE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 -]*$")
ROW = re.compile(r'^\| <a id="([^"]*)"></a>([^|]*?) \|')
LINK = re.compile(r"\]\(([^)\s]+)\)")


def role_id(name):
    """Return the anchor id of the role NAME: lower case, spaces replaced by hyphens."""
    return name.lower().replace(" ", "-")


def read_catalog():
    """Return the rows of the role catalog as a list of (anchor id, role name)."""
    _, body = parse(CATALOG.read_text(encoding="utf-8"), str(CATALOG))
    lines = body.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| Role "))
    rows = []
    for line in lines[start + 2 :]:
        if not line.startswith("|"):
            break
        match = ROW.match(line)
        if not match:
            raise AssertionError(f"role row without an anchor at the start: {line}")
        rows.append((match.group(1), match.group(2).strip()))
    return rows


class RoleCatalogTest(unittest.TestCase):
    def setUp(self):
        self.rows = read_catalog()
        self.names = {name for _, name in self.rows}

    def test_catalog_has_the_columns_and_roles(self):
        _, body = parse(CATALOG.read_text(encoding="utf-8"), str(CATALOG))
        self.assertIn("| Role | Description | Current role holders |", body)
        self.assertTrue(self.rows, "the role catalog contains no role")
        self.assertEqual(len(self.names), len(self.rows), "duplicate role name")

    def test_role_names_and_anchors_follow_the_rules(self):
        for anchor, name in self.rows:
            with self.subTest(role=name):
                self.assertRegex(name, ROLE_NAME)
                self.assertEqual(anchor, role_id(name))

    def test_roles_of_the_organization_have_no_role_holders(self):
        self.assertLessEqual(set(ORGANIZATION_ROLES), self.names)
        _, body = parse(CATALOG.read_text(encoding="utf-8"), str(CATALOG))
        for line in body.splitlines():
            match = ROW.match(line)
            if match and match.group(2).strip() in ORGANIZATION_ROLES:
                self.assertEqual(line.rstrip().split("|")[-2].strip(), "", line)

    def test_owner_approvers_and_organization_roles_are_roles_of_the_catalog(self):
        checked = 0
        for path in aims_documents():
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---"):
                continue
            data, _ = parse(text, str(path))
            roles = []
            if "owner" in data:
                roles.append(data["owner"])
            for key in ("approvers", "organization_roles"):
                value = data.get(key, [])
                roles.extend(value if isinstance(value, list) else [value])
            for role in roles:
                with self.subTest(document=path.name, role=role):
                    self.assertIn(role, self.names)
                    checked += 1
        self.assertGreater(checked, 0, "no document with owner or approvers found")

    def test_links_to_roles_point_to_existing_anchors(self):
        headings = re.findall(r"^## (.+)$", CATALOG.read_text(encoding="utf-8"), re.M)
        anchors = {anchor for anchor, _ in self.rows} | {role_id(name) for name in headings}
        checked = 0
        for path in aims_documents():
            for target in LINK.findall(path.read_text(encoding="utf-8")):
                file, _, fragment = target.partition("#")
                linked = (path.parent / file).resolve() if file else path.resolve()
                if linked != CATALOG.resolve() or not fragment:
                    continue
                with self.subTest(document=path.name, link=target):
                    self.assertIn(fragment, anchors)
                    checked += 1
        self.assertGreater(checked, 0, "no link to a role found")


if __name__ == "__main__":
    unittest.main()
