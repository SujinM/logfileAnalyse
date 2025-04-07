import unittest
from src.parsers.log_parser import LogParser

class TestLogParser(unittest.TestCase):

    def setUp(self):
        self.parser = LogParser()

    def test_parse_valid_log(self):
        log_data = "INFO: User logged in\nERROR: Failed to load resource"
        expected_output = [
            {"level": "INFO", "message": "User logged in"},
            {"level": "ERROR", "message": "Failed to load resource"}
        ]
        self.parser.parse(log_data)
        self.assertEqual(self.parser.get_parsed_data(), expected_output)

    def test_parse_empty_log(self):
        log_data = ""
        expected_output = []
        self.parser.parse(log_data)
        self.assertEqual(self.parser.get_parsed_data(), expected_output)

    def test_parse_invalid_log_format(self):
        log_data = "Invalid log entry"
        with self.assertRaises(ValueError):
            self.parser.parse(log_data)

if __name__ == '__main__':
    unittest.main()