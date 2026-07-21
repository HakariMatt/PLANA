from __future__ import annotations

import sys
from enum import Enum
from typing import Tuple
from helpers import Loc

class _Level(Enum):
    NOTE = "note"
    WARNING = "warning"
    ERROR = "error"

def _colours(stream=sys.stderr):
    if not hasattr(stream, "isatty") or not stream.isatty():
        return {"reset": "", "bold": "", "red": "", "yellow": "", "cyan": "", "dim": ""}
    return {
        "reset": "\033[0m",
        "bold": "\033[1m",
        "red": "\033[31m",
        "yellow": "\033[33m",
        "cyan": "\033[36m",
        "dim": "\033[2m",
    }

class Diag:

    def __init__(self, filename: str, source: str, stream=sys.stderr):
        self.filename = filename
        self._lines = source.splitlines()
        self._stream = stream
        self._errors = 0
        self._warnings = 0

    def error(self, loc: Loc, message: str, *, length: int = 1) -> None:
        self._errors += 1
        self._emit(_Level.ERROR, loc, message, length)

    def warning(self, loc: Loc, message: str, *, length: int = 1) -> None:
        self._warnings += 1
        self._emit(_Level.WARNING, loc, message, length)

    def note(self, loc: Loc, message: str, *, length: int = 1) -> None:
        self._emit(_Level.NOTE, loc, message, length)

    def fatal(self, loc: Loc, message: str, *, length: int = 1) -> None:
        self._errors += 1
        self._emit(_Level.ERROR, loc, message, length)
        raise SystemExit(1)

    @property
    def error_count(self) -> int:
        return self._errors

    @property
    def warning_count(self) -> int:
        return self._warnings

    def ok(self) -> bool:
        return self._errors == 0

    def print_summary(self) -> int:
        parts: list[str] = []
        if self._errors:
            parts.append(f"{self._errors} Error{'s' if self._errors != 1 else ''}")
        if self._warnings:
            parts.append(
                f"{self._warnings} Warning{'s' if self._warnings != 1 else ''}"
            )
        if parts:
            print(", ".join(parts), file=self._stream)
        return self._errors

    def _emit(self, level: _Level, loc: Loc, message: str, length: int) -> None:
        c = _colours(self._stream)
        line = loc.line
        col = loc.col

        level_colour = {
            _Level.ERROR: c["red"],
            _Level.WARNING: c["yellow"],
            _Level.NOTE: c["cyan"],
        }[level]

        loc_str = str(loc)
        label = level.value
        header = (
            f"{c['bold']}{loc_str}{c['reset']}: "
            f"{level_colour}{c['bold']}{label}{c['reset']}: "
            f"{message}"
        )
        print(header, file=self._stream)

        if line < 1 or line > len(self._lines):
            return

        src_line = self._lines[line - 1]
        line_no = str(line)
        margin = len(line_no) + 1

        gutter = f"{c['dim']}{line_no} |{c['reset']} "
        blank_gutter = " " * (margin + 1)

        print(f"{gutter}{src_line}", file=self._stream)

        caret_col = max(col - 1, 0)
        prefix_raw = src_line[:caret_col]
        prefix_vis = prefix_raw.expandtabs(4)
        indent = len(prefix_vis) + 1

        length = max(length, 1)
        if length == 1:
            marker = "^"
        else:
            marker = "^" + "-" * (length - 1)

        caret_line = (
            f"{blank_gutter}"
            f"{' ' * indent}"
            f"{level_colour}{c['bold']}{marker}{c['reset']}"
            f"{level_colour}here{c['reset']}"
        )
        print(caret_line, file=self._stream)
