"""Step A solution text — Logic Track (FR-SOL-01 / D-SOL-01, row-major FR-OUT-01)."""

from collections.abc import Mapping

from entity.constants import DECIMAL_PLACES, ROW_MAJOR_AXES


def _format_number(value: float) -> str:
    return f"{round(value, DECIMAL_PLACES):.{DECIMAL_PLACES}f}"


def solve_step_a(
    source_unit: str,
    source_value: float,
    conversions: Mapping[str, float],
) -> str:
    """
    Build Step A solution lines: source → each target in row-major order.

    Returns newline-joined FR-OUT-01 lines (no trailing newline).
    """
    source_text = _format_number(source_value)
    ordered = [name for name in ROW_MAJOR_AXES if name in conversions]
    ordered.extend(name for name in conversions if name not in ROW_MAJOR_AXES)
    lines = [
        f"{source_text} {source_unit} = {_format_number(conversions[name])} {name}"
        for name in ordered
    ]
    return "\n".join(lines)
