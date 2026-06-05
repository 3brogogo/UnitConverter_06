from collections.abc import Mapping

from entity.constants import ROW_MAJOR_AXES, ROW_MAJOR_ROW


def find_blank_coords(result: Mapping[str, float]) -> list[tuple[int, int]]:
    """Return row-major coords of missing axis keys in a conversion result map."""
    return [
        (ROW_MAJOR_ROW, col)
        for col, axis in enumerate(ROW_MAJOR_AXES)
        if axis not in result
    ]
