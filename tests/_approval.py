"""Golden Master approval helpers — conversion output and error code text format (SSOT)."""

from __future__ import annotations

import os
from pathlib import Path

_TESTS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _TESTS_DIR.parent


def format_error_code(code: str) -> str:
    """Format error code string (e.g. ``UI_UNSOLVABLE``)."""
    if not code or not isinstance(code, str):
        raise ValueError(f"error code must be non-empty str, got {code!r}")
    return f"error: {code}\n"


def format_actual(actual: str) -> str:
    """Normalize ``actual`` to canonical golden text (trailing newline)."""
    if not isinstance(actual, str):
        raise ValueError(f"actual must be str, got {type(actual).__name__}")
    text = actual.strip("\n")
    if text.startswith("error:"):
        return text + "\n"
    if not text:
        raise ValueError("actual must be non-empty str")
    return text + "\n"


def _golden_path(relative: str) -> Path:
    path = Path(relative)
    if path.is_absolute():
        return path
    return _PROJECT_ROOT / relative


def assert_matches_golden(actual: str, relative: str) -> None:
    """
    Compare ``actual`` to ``relative`` golden file under the project root.

    Set environment variable ``UPDATE_GOLDEN=1`` to (re)write the approved file.
    """
    expected = format_actual(actual)
    golden = _golden_path(relative)

    if os.environ.get("UPDATE_GOLDEN") == "1":
        golden.parent.mkdir(parents=True, exist_ok=True)
        golden.write_text(expected, encoding="utf-8", newline="\n")
        return

    if not golden.is_file():
        raise AssertionError(
            f"golden missing: {golden}\n"
            f"run with UPDATE_GOLDEN=1 to create from actual:\n{expected}"
        )

    approved = golden.read_text(encoding="utf-8")
    if approved.endswith("\r\n"):
        approved = approved.replace("\r\n", "\n")
    if not approved.endswith("\n"):
        approved += "\n"

    if approved == expected:
        return

    raise AssertionError(
        f"golden mismatch: {golden}\n"
        f"--- expected (actual)\n{expected}"
        f"--- approved (golden)\n{approved}"
    )
