# Transfer Log Project

## Overview
The Transfer Log Project is a Python application that facilitates the transfer of files and directories using `rsync`. It logs the transfer process, including successful transfers and any errors that may occur. This project is designed to be easily extendable with utility functions and comprehensive testing.

## Features
- Transfer files and directories using `rsync`.
- Log transfer activities, including timestamps and error messages.
- Support for dry runs to preview transfers without making changes.
- Extendable utility functions for additional features.

## Installation
To get started with the Transfer Log Project, clone the repository and install the required dependencies. You can do this by running the following commands:

```bash
git clone <repository-url>
cd transferlog_project
pip install -r requirements.txt
```

## Usage
To use the `transferlog.py` script, run the following command in your terminal:

```bash
python src/transferlog.py <source> <destination> <log_file> [--rsync-options <options>] [--dry-run]
```

### Arguments
- `<source>`: The source directory or file to transfer.
- `<destination>`: The destination directory where the files will be transferred.
- `<log_file>`: The path to the log file where transfer logs will be written.
- `--rsync-options`: Optional additional options for `rsync`.
- `--dry-run`: Optional flag to perform a dry run without transferring any files.

## Running Tests
To ensure the functionality of the application, unit tests are provided. You can run the tests using the following command:

```bash
python -m unittest discover -s tests
```

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.