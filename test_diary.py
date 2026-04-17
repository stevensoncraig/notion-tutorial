import unittest
from unittest.mock import patch
import diary  # your diary.py module
from datetime import datetime
import tempfile
import os
from io import StringIO
from entry import Entry

class TestDiary(unittest.TestCase):
    def setUp(self):
        self.entries = [
            {"unique_id": 1, "title": "Test Day", "content": "Just testing!", "tags": "test, ok", "created_at": "2024-05-23T10:00:00"}
        ]

        # Create a temp file for testing
        self.tempfile = tempfile.NamedTemporaryFile(delete=False)
        self.filename = self.tempfile.name
        self.tempfile.close()

    def tearDown(self):
        # Always clean up temp files!
        os.remove(self.filename)

    def test_create_entry(self):
        entry = self.entries[0]

        # Call the function to test
        result = diary.create_entry(entry["unique_id"], entry["title"], entry["content"], entry["tags"])
        
        # Assertions about the output
        self.assertEqual(result["unique_id"], 1)
        self.assertEqual(result["title"], "Test Day")
        self.assertEqual(result["content"], "Just testing!")
        self.assertEqual(result["tags"], "test, ok")
        # self.assertIn(result.created_at"created_at", )

    def test_save_entry_to_file(self):
        # Should be empty at first
        loaded_entries = diary.load_entries(self.filename)
        self.assertEqual(loaded_entries, [])

        # Add one entry and save
        entry = {"unique_id": 1, "title": "Test Day", "content": "Just testing!", "tags": "test, ok", "created_at": "2024-05-23T10:00:00"}
        entries = [entry]
        diary.save_entries(entries, self.filename)

        # Now load from file and check
        loaded_entries = diary.load_entries(self.filename)
        self.assertEqual(len(loaded_entries), 1)
        self.assertEqual(loaded_entries[0]["title"], "Test Day")
        self.assertEqual(loaded_entries[0]["content"], "Just testing!")
        self.assertEqual(loaded_entries[0]["tags"], "test, ok")
        self.assertIn("created_at", loaded_entries[0])

    def test_view_all_entries(self):
        entries = self.entries

        expected_output = (
            "Your Diary Entry:\n"
            "Unique_id: 1\n"
            "Title: Test Day\n"
            "Content: Just testing!\n"
            "Tags: test, ok\n"
            "Date created: May 23 2024 10:00AM\n"
            "---\n"
        )

        with patch('sys.stdout', new=StringIO()) as fake_out:
            diary.view_all_entries(entries)
            self.assertEqual(fake_out.getvalue().strip(), expected_output.strip())

    def test_view_all_entries_empty(self):
        # Should be empty at first
        loaded_entries = diary.load_entries(self.filename)
        self.assertEqual(loaded_entries, [])

        expected_output = (
            "No entries yet!\n"
        )

        with patch('sys.stdout', new=StringIO()) as fake_out:
            diary.view_all_entries(loaded_entries)
            self.assertEqual(fake_out.getvalue().strip(), expected_output.strip())
    
    def test_find_entries_by_title_exact(self):
        # Instead of printing, modify your function to RETURN found entries for easier testing!
        found = diary.find_entries_by_title(self.entries, "test day")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["title"], "Test Day")
    
    def test_find_entries_by_tag(self):
        entries = [
            {"unique_id": 1, "title": "Day One", "content": "Hello", "tags": ["travel", "fun"], "created_at": "2024-05-23T10:00:00"},
            {"unique_id": 2, "title": "Day Two", "content": "World", "tags": ["work"], "created_at": "2024-05-24T10:00:00"},
        ]
        found = diary.find_entries_by_tag(entries, "travel")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["title"], "Day One")

    def test_find_entries_by_tag_no_match(self):
        found = diary.find_entries_by_tag(self.entries, "nonexistent")
        self.assertEqual(found, [])

    def test_edit_entry_updates_fields(self):
        result = diary.edit_entry(self.entries, 1, new_title="Updated", new_content="New content", new_tags=["tag2", "tag3"])
        self.assertTrue(result)
        entry = self.entries[0]
        self.assertEqual(entry["title"], "Updated")
        self.assertEqual(entry["content"], "New content")
        self.assertEqual(entry["tags"], ["tag2", "tag3"])
        # Check that created_at is now later than the original
        self.assertGreater(datetime.fromisoformat(entry["created_at"]), datetime.fromisoformat("2024-05-23T10:00:00"))

    def test_edit_entry_invalid_id(self):
        result = diary.edit_entry(self.entries, 99, new_title="Should Fail")
        self.assertFalse(result)
        self.assertEqual(self.entries[0]["title"], "Test Day")  # Should be unchanged

if __name__ == "__main__":
    unittest.main()