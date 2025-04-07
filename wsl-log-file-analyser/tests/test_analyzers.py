import unittest
from src.analyzers.log_analyzer import LogAnalyzer

class TestLogAnalyzer(unittest.TestCase):

    def setUp(self):
        self.analyzer = LogAnalyzer()

    def test_analyze_logs(self):
        # Sample log data for testing
        log_data = [
            "INFO: User logged in",
            "ERROR: Failed to load resource",
            "INFO: User logged out"
        ]
        result = self.analyzer.analyze_logs(log_data)
        expected_result = {
            "info": 2,
            "error": 1
        }
        self.assertEqual(result, expected_result)

    def test_generate_report(self):
        # Sample analysis result for testing
        analysis_result = {
            "info": 2,
            "error": 1
        }
        report = self.analyzer.generate_report(analysis_result)
        expected_report = "Log Analysis Report:\nINFO: 2\nERROR: 1\n"
        self.assertEqual(report, expected_report)

if __name__ == '__main__':
    unittest.main()