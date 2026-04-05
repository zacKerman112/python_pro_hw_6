import shutil
import os
from typing import Optional, Type, Any


class BackupManager:
    """A context manager that creates a temporary backup of a file and restores it if an error occurs."""

    def __init__(self, filename: str) -> None:
        """Initialize with the target filename and define the backup path."""
        self.filename: str = filename
        self.backup: str = filename + ".bak"

    def __enter__(self) -> str:
        """Create a backup copy of the file and return the filename for processing."""
        shutil.copy2(self.filename, self.backup)
        return self.filename

    def __exit__(
            self,
            exc_type: Optional[Type[BaseException]],
            exc_val: Optional[BaseException],
            exc_tb: Optional[Any]
    ) -> bool:
        """Remove backup on success or restore the original file if an exception was raised."""
        if exc_type is None:
            os.remove(self.backup)
        else:
            os.replace(self.backup, self.filename)
            print("ERROR! The file has been restored from backup.")

        return False


# Usage example:
with BackupManager("data.txt") as file_to_edit:
    with open(file_to_edit, "a", encoding="utf-8") as f:
        f.write("\nNew experimental data.")
        # If an error happened here, the .bak file would replace the corrupted data.txt