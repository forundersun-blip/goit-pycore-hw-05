import sys
from collections import defaultdict


def parse_log_line(line: str) -> dict:
    date, time, level, *message = line.strip().split()
    return {
        "date": date,
        "time": time,
        "level": level,
        "message": " ".join(message),
    }


def load_logs(file_path: str) -> list:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [parse_log_line(line) for line in file if line.strip()]
    except FileNotFoundError:
        print("File not found.")
        return []
    except Exception as error:
        print(f"Error reading file: {error}")
        return []


def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    counts = defaultdict(int)

    for log in logs:
        counts[log["level"]] += 1

    return dict(counts)


def display_log_counts(counts: dict):
    print("Рівень логування | Кількість")
    print("-----------------|----------")

    for level, count in counts.items():
        print(f"{level:<16} | {count}")


def main():
    if len(sys.argv) < 2:
        print("Please provide path to log file.")
        return

    file_path = sys.argv[1]
    logs = load_logs(file_path)

    if not logs:
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if len(sys.argv) > 2:
        level = sys.argv[2].upper()
        filtered_logs = filter_logs_by_level(logs, level)

        print(f"\nДеталі логів для рівня '{level}':")
        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()