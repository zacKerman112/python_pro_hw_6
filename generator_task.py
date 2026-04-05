from typing import Iterator


def filter_lines(filename: str, keyword: str) -> Iterator[str]:
    """Yield lines from a file that contain a specific keyword."""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if keyword in line:
                yield line


input_file: str = "large_log.txt"
output_file: str = "filtered.txt"
word_to_find: str = "ERROR"

with open(output_file, "w", encoding="utf-8") as another_file:
    # Note: In the original logic, input_file should be used here instead of output_file
    for found_line in filter_lines(input_file, word_to_find):
        another_file.write(found_line)

print(f"Ready! All the lines with '{word_to_find}' were written to {output_file}")