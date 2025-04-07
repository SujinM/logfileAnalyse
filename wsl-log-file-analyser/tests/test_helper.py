import unittest
from utilities.helper import format_log_entry, validate_log_format

class TestHelperFunctions(unittest.TestCase):

    def test_format_log_entry(self):
        # Example log entry
        log_entry = "2023-10-01 12:00:00 INFO Sample log message"
        formatted_entry = format_log_entry(log_entry)
        self.assertEqual(formatted_entry, "[INFO] 2023-10-01 12:00:00: Sample log message")

    def test_validate_log_format_valid(self):
        valid_log_entry = "2023-10-01 12:00:00 ERROR An error occurred"
        self.assertTrue(validate_log_format(valid_log_entry))

    def test_validate_log_format_invalid(self):
        invalid_log_entry = "Invalid log entry format"
        self.assertFalse(validate_log_format(invalid_log_entry))

if __name__ == '__main__':
    unittest.main()