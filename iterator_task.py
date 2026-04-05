from typing import List, Iterator

class ReverseFileIterator:
    """An iterator that reads a file and yields lines in reverse order."""

    def __init__(self, filename: str) -> None:
        """Initialize the iterator with a filename."""
        self.filename: str = filename
        self.index: int = 0
        self.lines: List[str] = []

    def __iter__(self) -> Iterator[str]:
        """Read the file into memory and return the iterator instance."""
        with open(self.filename, 'r', encoding="utf-8") as file:
            self.lines = file.readlines()

        self.index = len(self.lines) - 1
        return self

    def __next__(self) -> str:
        """Return the next line from the end of the file."""
        if self.index < 0:
            raise StopIteration

        line: str = self.lines[self.index]
        self.index -= 1

        return line.strip()