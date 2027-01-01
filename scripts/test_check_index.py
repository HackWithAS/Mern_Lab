"""Synthetic index fixtures; no coursework edits."""
from pathlib import Path
import tempfile
import unittest
from check_index import inspect_index, exact_file


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.rows = []
        for n in range(1, 16):
            folder = self.root / f"Assignment_{n:02d}"
            folder.mkdir()
            for name in ("Readme.md", "example.html"):
                (folder / name).write_text("synthetic", encoding="utf-8")
            self.rows.append(f"| {n} | Topic | [Guide](Assignment_{n:02d}/Readme.md) | [Example](Assignment_{n:02d}/example.html) |")

    def document(self, rows):
        return "## Assignment index\n" + "\n".join(rows) + "\n## Review\n"

    def test_complete_index(self):
        self.assertEqual(inspect_index(self.root, self.document(self.rows)), ([], 30))

    def test_missing_duplicate_or_out_of_order_row(self):
        for rows in [self.rows[:-1], self.rows + [self.rows[-1]],
                     [self.rows[1], self.rows[0], *self.rows[2:]]]:
            with self.subTest(rows=len(rows)):
                errors, _ = inspect_index(self.root, self.document(rows))
                self.assertTrue(any("1 through 15" in error for error in errors))

    def test_case_mismatch_and_wrong_assignment(self):
        rows = self.rows.copy()
        rows[0] = rows[0].replace("Readme.md", "readme.md").replace("Assignment_01/example", "Assignment_02/example")
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertEqual(len(errors), 2)
        self.assertIn("non-exact", errors[0])
        self.assertIn("outside", errors[1])

    def test_unsafe_relative_links(self):
        for target in ["../secret", "Assignment_01/%2e%2e/example.html",
                       "https://example.test/Assignment_01/Readme.md", "/Assignment_01/Readme.md"]:
            self.assertFalse(exact_file(self.root, target))

    def test_wrong_guide_link(self):
        rows = self.rows.copy()
        rows[0] = rows[0].replace("Readme.md", "example.html")
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertTrue(any("first link must be" in error for error in errors))

    def test_guide_in_topic_and_example_in_wrong_column_fail(self):
        rows = self.rows.copy()
        rows[0] = "| 1 | [Guide](Assignment_01/Readme.md) | [Example](Assignment_01/example.html) | |"
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertTrue(errors)

    def test_missing_or_extra_cells_fail(self):
        for row in [
            "| 1 | [Guide](Assignment_01/Readme.md) | [Example](Assignment_01/example.html) |",
            self.rows[0] + " unexpected |",
        ]:
            with self.subTest(row=row):
                rows = self.rows.copy()
                rows[0] = row
                self.assertTrue(inspect_index(self.root, self.document(rows))[0])

    def test_only_plain_local_file_targets_are_verified(self):
        for alias in ["Assignment_01/example.html#missing", "Assignment_01/example.html?v=1",
                      "Assignment_01/exam\tple.html"]:
            with self.subTest(alias=alias):
                self.assertFalse(exact_file(self.root, alias))

    def test_missing_link(self):
        rows = self.rows.copy()
        rows[0] = "| 1 | Topic | [Guide](Assignment_01/Readme.md) | |"
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertTrue(any("guide and at least one example" in error for error in errors))

    def test_repeated_guide_does_not_count_as_an_example(self):
        rows = self.rows.copy()
        rows[0] = rows[0].replace("example.html", "Readme.md")
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertTrue(any("example" in error.lower() for error in errors), errors)

    def test_duplicate_example_aliases_do_not_count_as_separate_files(self):
        rows = self.rows.copy()
        rows[0] = rows[0][:-1] + " [Duplicate](Assignment_01/./%65xample.html) |"
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertTrue(any("duplicate" in error.lower() for error in errors), errors)

    def test_text_output_and_html_are_both_valid_examples(self):
        (self.root / "Assignment_01" / "terminal-output.txt").write_text("synthetic", encoding="utf-8")
        rows = self.rows.copy()
        rows[0] = rows[0].replace("example.html", "terminal-output.txt")
        self.assertEqual(inspect_index(self.root, self.document(rows)), ([], 30))

    def test_non_example_file_is_not_an_example(self):
        (self.root / "Assignment_01" / "notes.md").write_text("synthetic", encoding="utf-8")
        rows = self.rows.copy()
        rows[0] = rows[0].replace("example.html", "notes.md")
        errors, _ = inspect_index(self.root, self.document(rows))
        self.assertTrue(any("example" in error.lower() for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
