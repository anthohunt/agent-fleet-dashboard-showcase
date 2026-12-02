"""Checks that keep the showcase honest: every image and local link
resolves, both languages stay in step, media files are valid and no
private data slips into the published text."""

import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


def links(path):
    return LINK.findall(path.read_text(encoding="utf-8"))


def local_targets(path):
    for target in links(path):
        if not re.match(r"^[a-z]+:", target) and not target.startswith("#"):
            yield target.split("#", 1)[0]


def published_files():
    skip = {".git", "tests"}
    for path in ROOT.rglob("*"):
        if path.is_file() and not skip.intersection(path.relative_to(ROOT).parts):
            if path.suffix in {".md", ".svg"} and path.name not in {"audit-0212.md", "revue-0212.FINI.md"}:
                yield path


class LocalLinks(unittest.TestCase):
    def test_every_local_link_and_image_exists(self):
        for readme in READMES:
            for target in local_targets(readme):
                with self.subTest(readme=readme.name, target=target):
                    self.assertTrue((ROOT / target).is_file(), f"missing {target}")

    def test_each_readme_opens_with_the_real_capture(self):
        for readme in READMES:
            first_image = re.search(r"!\[[^\]]+\]\(([^)]+)\)", readme.read_text("utf-8"))
            with self.subTest(readme=readme.name):
                self.assertIsNotNone(first_image)
                self.assertRegex(first_image.group(1), r"^docs/demo(\.fr)?\.gif$")

    def test_external_links_use_https(self):
        for readme in READMES:
            for target in links(readme):
                if re.match(r"^[a-z]+:", target):
                    with self.subTest(readme=readme.name, target=target):
                        self.assertTrue(target.startswith("https://"), target)


class Structure(unittest.TestCase):
    def test_one_title_per_readme(self):
        for readme in READMES:
            titles = [l for l in readme.read_text("utf-8").splitlines() if l.startswith("# ")]
            with self.subTest(readme=readme.name):
                self.assertEqual(len(titles), 1, titles)

    def test_both_languages_have_the_same_sections(self):
        def count(path):
            return sum(1 for l in path.read_text("utf-8").splitlines() if l.startswith("## "))

        self.assertEqual(count(READMES[0]), count(READMES[1]))

    def test_both_languages_define_the_same_number_of_measures(self):
        def rows(path):
            text = path.read_text("utf-8")
            return len(re.findall(r"^\| (?!Measure|Mesure|---)[^|]+\|[^|]+\|$", text, re.M))

        self.assertEqual(rows(READMES[0]), 5)
        self.assertEqual(rows(READMES[1]), 5)

    def test_license_is_present(self):
        self.assertIn("All rights reserved", (ROOT / "LICENSE").read_text("utf-8"))


class Media(unittest.TestCase):
    def test_gifs_are_real_gifs(self):
        for name in ("demo.gif", "demo.fr.gif"):
            data = (ROOT / "docs" / name).read_bytes()
            with self.subTest(name=name):
                self.assertIn(data[:6], (b"GIF87a", b"GIF89a"))
                width = int.from_bytes(data[6:8], "little")
                self.assertGreaterEqual(width, 800)
                self.assertLess(len(data), 5 * 1024 * 1024, "keep the GIF under 5 MB")

    def test_svgs_are_well_formed_and_titled(self):
        for name in ("architecture.svg", "architecture.fr.svg"):
            root = ET.parse(ROOT / "docs" / name).getroot()
            with self.subTest(name=name):
                self.assertTrue(root.tag.endswith("svg"))
                self.assertTrue(any(el.tag.endswith("title") for el in root.iter()))


class PrivateData(unittest.TestCase):
    PATTERNS = {
        "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
        "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "local path": re.compile(r"(/home/|/Users/|[A-Z]:\\\\)"),
        "secret": re.compile(r"(api[_-]?key|token|password|secret)\s*[:=]", re.I),
        "private key": re.compile(r"BEGIN [A-Z ]*PRIVATE KEY"),
        "Tailscale host": re.compile(r"\.ts\.net\b"),
        "vendor name": re.compile(r"\bdell\b", re.I),
    }

    def test_no_private_data_in_published_text(self):
        for path in published_files():
            text = path.read_text("utf-8")
            for label, pattern in self.PATTERNS.items():
                with self.subTest(file=str(path.relative_to(ROOT)), check=label):
                    self.assertIsNone(pattern.search(text), f"{label} found")

    def test_no_agent_settings_committed(self):
        tracked = subprocess.run(
            ["git", "ls-files", ".claude"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout
        self.assertEqual(tracked.strip(), "", "agent settings must not be published")


if __name__ == "__main__":
    unittest.main()
