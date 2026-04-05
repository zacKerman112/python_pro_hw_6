import json
import os
from typing import Any, Dict, Optional, Type


class ConfigManager:
    """A context manager for handling JSON configuration files with automatic saving."""

    def __init__(self, filename: str) -> None:
        """Initialize the manager with a target JSON filename."""
        self.filename: str = filename
        self.config: Dict[str, Any] = {}

    def __enter__(self) -> Dict[str, Any]:
        """Load the JSON file if it exists and return the configuration dictionary."""
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as file:
                self.config = json.load(file)
        else:
            self.config = {}

        return self.config

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc_val: Optional[BaseException],
        exc_tb: Optional[Any]
    ) -> None:
        """Save the current configuration state to the JSON file on exit."""
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.config, file, indent=4, ensure_ascii=False)
        print(f"Config is successfully saved in {self.filename}")


with ConfigManager("settings.json") as config:
    config["user_name"] = "Admin_Python"
    config["volume"] = 80
    config["dark_mode"] = True

    print(f"In the config: {config}")