# Logfile Analyse Project

This project is a Python-based tool designed to analyze log files and text files. It provides utilities for parsing, analyzing, and transferring log data efficiently.

## Project Structure

```
logfileAnalyse/
├── src/
│   ├── main.py               # Entry point for the application
│   ├── analyzers/            # Contains log analysis modules
│   │   └── log_analyzer.py   # Core log analysis logic
│   ├── parsers/              # Contains log parsing modules
│   │   └── log_parser.py     # Core log parsing logic
├── utilities/
│   └── helper.py             # Helper functions and utilities
├── tests/
│   ├── test_analyzers.py     # Unit tests for analyzers
│   ├── test_parsers.py       # Unit tests for parsers
│   └── test_helper.py        # Unit tests for utilities
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## Features

- **Log Parsing**: Extract and process data from log files.
- **Log Analysis**: Analyze log data for patterns, errors, or specific information.
- **Data Transfer**: Transfer log files using `rsync` with logging and dry-run support.
- **Utilities**: Helper functions to support parsing and analysis.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/logfileAnalyse.git
   cd logfileAnalyse
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Transfer Log Files
Use the `transferlog.py` script to transfer log files between directories with logging:
```bash
python src/transferlog.py <source> <destination> <log_file> [--rsync-options <options>] [--dry-run]
```

Example:
```bash
python src/transferlog.py /var/logs /backup/logs transfer.log --rsync-options --delete --dry-run
```

### Analyze Logs
Run the main script to analyze logs:
```bash
python src/main.py
```

## Testing

Run unit tests using `pytest`:
```bash
pytest tests/
```

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Commit your changes and submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

Created by Sujin.
