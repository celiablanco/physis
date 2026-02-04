from __future__ import annotations

import os
import sys
from datetime import datetime


class Log:
    @staticmethod
    def status(message: str) -> None:
        print(message)

    @staticmethod
    def debug(message: str) -> None:
        print(f"DEBUG {message}")

    @staticmethod
    def error(message: str | Exception) -> None:
        if isinstance(message, Exception):
            print(f"ERROR {message}")
            return
        print(f"ERROR {message}")

    @staticmethod
    def get_full_timestamp() -> str:
        return datetime.now().strftime("%Y.%B.%d %H:%M:%S")

    @staticmethod
    def get_timestamp() -> str:
        return datetime.now().strftime("%Y.%m.%d-%H.%M")

    @staticmethod
    def get_runtime_info() -> str:
        return "".join(
            [
                f"PYTHON VERSION: {sys.version}\n",
                f"PYTHON EXECUTABLE: {sys.executable}\n",
                f"CWD: {os.getcwd()}\n",
                f"OS: {os.name}\n",
            ]
        )

    @staticmethod
    def print_memory_info() -> None:
        # Cross-platform memory info is non-trivial; keep a placeholder.
        Log.status("Memory info: not available (python runtime)")
