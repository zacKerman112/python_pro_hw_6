from typing import Iterator


def error_log_parser(file_path: str) -> Iterator[str]:
    """Yield lines from a log file that contain 4xx or 5xx HTTP status codes."""
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts: list[str] = line.split()
            # Assuming status code is the second to last element in a standard log format
            status_code: str = parts[-2]

            if status_code.startswith(('4', '5')):
                yield line


log_gen: Iterator[str] = error_log_parser("serverfile.txt")

with open("only_errors.txt", "w", encoding="utf-8") as out_file:
    for error_line in log_gen:
        out_file.write(error_line)

print("Processing complete: Error lines have been written to 'only_errors.txt'.")