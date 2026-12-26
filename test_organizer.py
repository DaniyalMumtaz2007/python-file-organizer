
import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from organizer import organize_files, get_unique_path


class TestOrganizer(unittest.TestCase):

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)

    def create_file(self, name, content="Test content"):
        file = self.folder / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
        return file

    def test_document_classification(self):
        self.create_file("report.pdf")
        organize_files(self.folder, execute=True)

        self.assertTrue(
            (self.folder / "Documents/report.pdf").exists()
        )

    def test_image_classification(self):
        self.create_file("photo.png")
        organize_files(self.folder, execute=True)

        self.assertTrue(
            (self.folder / "Images/photo.png").exists()
        )

    def test_uppercase_extension(self):
        self.create_file("photo.JPG")
        organize_files(self.folder, execute=True)

        self.assertTrue(
            (self.folder / "Images/photo.JPG").exists()
        )

    def test_unknown_extension(self):
        self.create_file("unknown.xyz")
        organize_files(self.folder, execute=True)

        self.assertTrue(
            (self.folder / "Others/unknown.xyz").exists()
        )

    def test_dry_run(self):
        file = self.create_file("report.pdf")
        organize_files(self.folder, execute=False)

        self.assertTrue(file.exists())
        self.assertFalse(
            (self.folder / "Documents").exists()
        )

    def test_duplicate_handling(self):
        original = self.create_file(
            "Documents/report.pdf", "Original content"
        )

        self.create_file(
            "report.pdf", "New content"
        )

        organize_files(self.folder, execute=True)

        renamed = self.folder / "Documents/report_1.pdf"

        self.assertTrue(renamed.exists())
        self.assertEqual(
            original.read_text(encoding="utf-8"),
            "Original content"
        )
        self.assertEqual(
            renamed.read_text(encoding="utf-8"),
            "New content"
        )

    def test_multiple_duplicates(self):
        self.create_file("Documents/report.pdf")
        self.create_file("Documents/report_1.pdf")

        target = self.folder / "Documents/report.pdf"

        self.assertEqual(
            get_unique_path(target).name,
            "report_2.pdf"
        )

    def test_permission_error(self):
        file = self.create_file("report.pdf")

        with patch(
            "organizer.shutil.move",
            side_effect=PermissionError("Access denied")
        ):
            organize_files(self.folder, execute=True)

        self.assertTrue(file.exists())

    def test_empty_directory(self):
        organize_files(self.folder, execute=True)

        self.assertEqual(
            list(self.folder.iterdir()), []
        )

    def test_idempotence(self):
        self.create_file("report.pdf")

        organize_files(self.folder, execute=True)
        before = sorted(self.folder.rglob("*"))

        organize_files(self.folder, execute=True)
        after = sorted(self.folder.rglob("*"))

        self.assertEqual(before, after)

    def test_existing_subdirectories(self):
        file = self.create_file("Existing/report.pdf")

        organize_files(self.folder, execute=True)

        self.assertTrue(file.exists())

    def test_invalid_directory(self):
        folder = self.folder / "nonexistent"

        organize_files(folder, execute=True)

        self.assertFalse(folder.exists())


if __name__ == "__main__":
    unittest.main()
