import sys
from datetime import datetime, timezone
from typing import TextIO


class AuditLogger:
    LEVELS = {"DEBUG": 0, "INFO": 1, "WARNING": 2, "ERROR": 3}

    def __init__(self, verbose: bool = False, output: TextIO = None):
        self._verbose = verbose
        self._output = output or sys.stderr

    @staticmethod
    def _timestamp() -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]

    def _log(self, level: str, message: str):
        if level == "DEBUG" and not self._verbose:
            return
        ts = self._timestamp()
        line = f"[{ts}] [{level}] {message}"
        print(line, file=self._output, flush=True)

    def debug(self, message: str):
        self._log("DEBUG", message)

    def info(self, message: str):
        self._log("INFO", message)

    def warning(self, message: str):
        self._log("WARNING", message)

    def error(self, message: str):
        self._log("ERROR", message)
