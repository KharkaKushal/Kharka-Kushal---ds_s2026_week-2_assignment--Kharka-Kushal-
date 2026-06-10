from __future__ import annotations

from collections.abc import Sequence


def mission_snapshot(
    items: Sequence[object],
) -> tuple[object | None, object | None]:
    """Return the first and last item in the supply list."""
    if len(items) == 0:
        return (None, None)
    return (items[0], items[-1])


def cargo_window(items: Sequence[object], start: int, size: int) -> list[object]:
    """
    Return up to `size` items from `items` starting at index `start`.
    """
    if start < 0 or start >= len(items) or size <= 0:
        return []
    return list(items[start : start + size])


def first_supply_index(items: Sequence[object], target: object) -> int:
    """Return the index of the first occurrence of `target`, else -1."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def supply_report(items: Sequence[object], target: object) -> tuple[int, int]:
    """Return (count, first_index) of `target`. (0, -1) if not found."""
    count = 0
    first_index = -1

    for i in range(len(items)):
        if items[i] == target:
            count += 1
            if first_index == -1:
                first_index = i

    return (count, first_index)


def priority_load(items: Sequence[object], urgent_item: object) -> list[object]:
    """New list with `urgent_item` at front. Does not mutate original."""
    return [urgent_item] + list(items)
