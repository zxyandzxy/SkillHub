from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import validate_repo as v


class RepositoryValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.write("README.md", "\u5171\u6536\u5f55 **1 \u9879**\n\n| Example | [Resources](external-skills/01-example.md) | 1 |\n")
        self.write("CATALOG.md", "# Catalog\n")
        self.write("config/AGENTS.md", "[Catalog](../CATALOG.md)\n")
        self.write("skills/research/example/SKILL.md", "[Guide](references/guide.md)\n")
        self.write("skills/research/example/references/guide.md", "# Guide\n")
        self.write("skills/research/example/agents/openai.yaml", 'interface:\n  display_name: "Example"\n  short_description: "Complete description"\n')
        self.write("research/research/example/RESEARCH.md", "[Skill](../../../skills/research/example/SKILL.md)\n")
        self.write("external-skills/01-example.md", "\u672c\u7c7b\u6536\u5f55 **1** \u9879\n\n## Example\uff081\uff09\n\n| Resource | URL |\n| --- | --- |\n| Example | [Link](https://example.com/) |\n\n## Comparison\n\n| X | Y |\n| --- | --- |\n| Extra | Row |\n")

    def write(self, path, text):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_clean_repository(self):
        self.assertEqual(v.check_repo(self.root), [])

    def test_missing_reference(self):
        (self.root / "skills/research/example/references/guide.md").unlink()
        self.assertTrue(any("invalid local link" in e for e in v.check_repo(self.root)))

    def test_unlinked_reference(self):
        self.write("skills/research/example/references/extra.md", "# Extra\n")
        self.assertTrue(any("unlinked reference" in e for e in v.check_repo(self.root)))

    def test_research_backlink(self):
        self.write("research/research/example/RESEARCH.md", "# Research\n")
        self.assertTrue(any("missing link" in e for e in v.check_repo(self.root)))

    def test_code_examples_and_external_links_are_ignored(self):
        self.write("skills/research/example/references/guide.md", "```md\n[Example](missing.md)\n```\n\n`[Example](missing.md)`\n\n[External](https://example.com/)\n[Anchor](#heading)\n")
        self.assertEqual(v.check_repo(self.root), [])

    def test_metadata_missing_or_incomplete(self):
        p = Path("agents/openai.yaml")
        for text in ('interface:\n  display_name: "Example"\n', 'interface:\n  display_name: Example\n  short_description: "Incomplete;"\n', 'interface:\n  display_name: Example\n  short_description: ""\n'):
            with self.subTest(text=text):
                self.assertTrue(v.metadata_errors(p, text))

    def test_missing_readme_row_and_stale_total(self):
        self.write("README.md", "\u5171\u6536\u5f55 **0 \u9879**\n")
        errors = v.check_repo(self.root)
        self.assertTrue(any("missing external index row" in e for e in errors))
        self.assertTrue(any("total must be 1" in e for e in errors))

    def test_external_count_mismatch(self):
        self.write("external-skills/01-example.md", "\u672c\u7c7b\u6536\u5f55 **2** \u9879\n\n## Example\uff082\uff09\n\n| Resource | URL |\n| --- | --- |\n| Example | [Link](https://example.com/) |\n")
        errors = v.check_repo(self.root)
        self.assertTrue(any("has 1 rows, expected 2" in e for e in errors))
        self.assertTrue(any("declared 2 resources, counted 1" in e for e in errors))

    def test_link_to_directory_and_percent_encoded_path(self):
        self.write("skills/research/example/references/guide.md", "[Directory](./)\n[Other](./file%20name.txt#anchor)\n")
        self.write("skills/research/example/references/file name.txt", "asset")
        self.assertEqual(v.check_repo(self.root), [])

    def test_duplicate_external_row(self):
        self.write("README.md", "\u5171\u6536\u5f55 **1 \u9879**\n\n| Example | [Resources](external-skills/01-example.md) | 1 |\n| Duplicate | [Resources](external-skills/01-example.md) | 1 |\n")
        self.assertTrue(any("duplicate external index row" in e for e in v.check_repo(self.root)))


if __name__ == "__main__":
    unittest.main()
