from pathlib import Path
from collections import Counter

LOG_FILE = "logs/application.log"
REPORT_FILE = "reports/analysis_report.txt"


def analyze_logs():
    log_counts = Counter()
    error_messages = Counter()

    try:
        with open(LOG_FILE, "r") as file:
            lines = file.readlines()

        if not lines:
            print("Log file is empty. Nothing to analyze.")
            return

        for line in lines:
            if "INFO" in line:
                log_counts["INFO"] += 1

            elif "WARNING" in line:
                log_counts["WARNING"] += 1

            elif "ERROR" in line:
                log_counts["ERROR"] += 1
                message = line.strip().split("ERROR", 1)[1].strip()
                error_messages[message] += 1

        report = []
        report.append("===== LOG ANALYSIS REPORT =====")
        report.append(f"Total INFO messages: {log_counts['INFO']}")
        report.append(f"Total WARNING messages: {log_counts['WARNING']}")
        report.append(f"Total ERROR messages: {log_counts['ERROR']}")

        report.append("\n===== TOP ERRORS =====")

        for message, count in error_messages.most_common():
            report.append(f"{message}: {count} occurrence(s)")

        report_content = "\n".join(report)

        print(report_content)

        Path(REPORT_FILE).parent.mkdir(parents=True, exist_ok=True)

        with open(REPORT_FILE, "w") as file:
            file.write(report_content)

        print(f"\nReport saved successfully to {REPORT_FILE}")

    except FileNotFoundError:
        print(f"Error: Log file not found: {LOG_FILE}")


if __name__ == "__main__":
    analyze_logs()
