import os
from typing import Iterator, Tuple, List


class FileIterator:
    """An iterator that yields filenames and their sizes from a specified directory."""

    def __init__(self, directory: str) -> None:
        """Initialize the iterator with a target directory path."""
        self.directory: str = directory
        self.filenames: List[str] = os.listdir(directory)
        self.index: int = 0

    def __iter__(self) -> Iterator[Tuple[str, int]]:
        """Return the iterator instance."""
        return self

    def __next__(self) -> Tuple[str, int]:
        """Return the next filename and its size in bytes."""
        if self.index >= len(self.filenames):
            raise StopIteration

        filename: str = self.filenames[self.index]
        full_path: str = os.path.join(self.directory, filename)

        file_information: os.stat_result = os.stat(full_path)
        file_size: int = file_information.st_size

        self.index += 1

        return filename, file_size


my_files: FileIterator = FileIterator('my_images')
for name, size in my_files:
    print(f"File: {name}, Size: {size} bytes")