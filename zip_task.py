import zipfile
from typing import Optional, Type, Any


class ZipManager:
    """A context manager for creating and automatically closing ZIP archives."""

    def __init__(self, archive_name: str) -> None:
        """Initialize the manager with the target archive name."""
        self.archive_name: str = archive_name
        self.archive: Optional[zipfile.ZipFile] = None

    def __enter__(self) -> zipfile.ZipFile:
        """Open the ZIP file in write mode and return the archive object."""
        self.archive = zipfile.ZipFile(self.archive_name, "w")
        return self.archive

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc_val: Optional[BaseException],
        exc_tb: Optional[Any]
    ) -> None:
        """Ensure the ZIP archive is properly closed upon exiting the context."""
        if self.archive:
            self.archive.close()
        print(f"The archive {self.archive_name} is good to go")


with ZipManager("mt_data.zip") as zip_file:
    zip_file.write("serverfile.txt", arcname="logs.txt")
    zip_file.write("settings.json")