# main.py

from analyzers.log_analyzer import LogAnalyzer
from parsers.log_parser import LogParser

def main():
    log_file_path = 'path/to/your/logfile.log'  # Specify the path to your log file here

    parser = LogParser()
    parsed_data = parser.parse(log_file_path)

    analyzer = LogAnalyzer()
    analyzer.analyze_logs(parsed_data)
    report = analyzer.generate_report()

    print(report)

if __name__ == "__main__":
    main()