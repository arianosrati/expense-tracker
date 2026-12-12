import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from exceptions import StorageError
from models import Expense
from storage import JsonStorage


class JsonStorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "expenses.json"
        self.storage = JsonStorage(self.path)

    def test_missing_file(self):
        self.assertEqual(self.storage.load(), [])

    def test_unicode_round_trip(self):
        expense = Expense(1, "قهوه", 80, "خوراک", "2026-01-15")
        self.storage.save([expense])
        self.assertEqual(self.storage.load()[0].to_dict(), expense.to_dict())
        self.assertIn("قهوه", self.path.read_text(encoding="utf-8"))

    def test_corrupted_json_is_not_overwritten(self):
        self.path.write_text("{broken", encoding="utf-8")
        with self.assertRaises(StorageError):
            self.storage.load()
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{broken")

    def test_invalid_json_schema(self):
        for payload in ({}, [{"id": 1}], [None]):
            self.path.write_text(json.dumps(payload), encoding="utf-8")
            with self.subTest(payload=payload), self.assertRaises(StorageError):
                self.storage.load()

    def test_duplicate_ids(self):
        item = Expense(1, "Coffee", 80, "Food", "2026-01-15")
        self.path.write_text(json.dumps([item.to_dict(), item.to_dict()]), encoding="utf-8")
        with self.assertRaises(StorageError):
            self.storage.load()

    def test_failed_replace_preserves_previous_file(self):
        item = Expense(1, "Coffee", 80, "Food", "2026-01-15")
        self.storage.save([item])
        original = self.path.read_bytes()
        with patch.object(Path, "replace", side_effect=PermissionError("Denied")):
            with self.assertRaises(StorageError):
                self.storage.save([])
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])
