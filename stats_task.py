import os
import csv
from PIL import Image
from typing import List, Iterator, Optional


class ImageMetadataIterator:
    """An iterator that extracts metadata from image files in a directory."""

    def __init__(self, directory: str) -> None:
        """Initialize the iterator with a target directory path."""
        self.directory: str = directory
        self.filenames: List[str] = os.listdir(directory)
        self.index: int = 0

    def __iter__(self) -> Iterator[List[str]]:
        """Return the iterator instance."""
        return self

    def __next__(self) -> List[str]:
        """Extract and return metadata for the next valid image file."""
        while self.index < len(self.filenames):
            filename: str = self.filenames[self.index]
            self.index += 1

            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                path: str = os.path.join(self.directory, filename)

                with Image.open(path) as img:
                    width, height = img.size
                    metadata: List[str] = [
                        filename,
                        str(img.format),
                        f"{height},{width}",
                        img.mode
                    ]
                    return metadata

        raise StopIteration


folder_path: str = "my_images"
output_file: str = "metadata.csv"

image_iter: ImageMetadataIterator = ImageMetadataIterator(folder_path)

with open(output_file, "w", newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['name', 'format', 'size', 'mode'])

    for row_data in image_iter:
        writer.writerow(row_data)
        print(f"Processed: {row_data[0]}")

print(f"Everything is ready! saved to {output_file}")