import unittest
from unittest.mock import patch, MagicMock
import subprocess
import os
import sys
from src.transferlog import transfer_data_log

class TestTransferDataLog(unittest.TestCase):

    @patch('subprocess.run')
    @patch('os.makedirs')
    def test_transfer_success(self, mock_makedirs, mock_run):
        mock_run.return_value = MagicMock(stdout='Transfer complete', stderr='', returncode=0)
        log_file = 'test_log.txt'
        
        transfer_data_log('source_dir', 'destination_dir', log_file)

        mock_makedirs.assert_called_once_with('destination_dir', exist_ok=True)
        mock_run.assert_called_once()
        with open(log_file, 'r') as f:
            log_contents = f.read()
        self.assertIn('Transfer successful: source_dir -> destination_dir', log_contents)

    @patch('subprocess.run')
    @patch('os.makedirs')
    def test_transfer_failure(self, mock_makedirs, mock_run):
        mock_run.side_effect = subprocess.CalledProcessError(1, 'rsync', output='Error', stderr='Transfer failed')
        log_file = 'test_log.txt'
        
        with self.assertRaises(SystemExit):
            transfer_data_log('source_dir', 'destination_dir', log_file)

        mock_makedirs.assert_called_once_with('destination_dir', exist_ok=True)
        with open(log_file, 'r') as f:
            log_contents = f.read()
        self.assertIn('Transfer failed: source_dir -> destination_dir', log_contents)

    @patch('subprocess.run')
    @patch('os.makedirs')
    def test_dry_run(self, mock_makedirs, mock_run):
        log_file = 'test_log.txt'
        
        transfer_data_log('source_dir', 'destination_dir', log_file, dry_run=True)

        mock_makedirs.assert_called_once_with('destination_dir', exist_ok=True)
        mock_run.assert_not_called()
        with open(log_file, 'r') as f:
            log_contents = f.read()
        self.assertIn('Dry run complete: source_dir -> destination_dir', log_contents)

if __name__ == '__main__':
    unittest.main()