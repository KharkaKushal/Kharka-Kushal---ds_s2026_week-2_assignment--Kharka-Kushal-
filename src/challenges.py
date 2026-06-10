from __future__ import annotations


def mission_snapshot(items: list[object]) -> tuple[object | None, object | None]:
    """Return a tuple of the first and last item in the supply list."""
    if len(items) == 0:
        return (None, None)
    return (items[0], items[-1])


def cargo_window(items: list[object], start: int, size: int) -> list[object]:
    """Return a new list with up to `size` items from `items` starting at `start`."""
    if start < 0 or start >= len(items) or size <= 0:
        return []
    return items[start:start + size]


def first_supply_index(items: list[object], target: object) -> int:
    """Return the index of the first occurrence of `target`, or -1 if not found."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def supply_report(items: list[object], target: object) -> tuple[int, int]:
    """Return (count, first_index) of `target` in `items`. Returns (0, -1) if not found."""
    count = 0
    first_index = -1

    for i in range(len(items)):
        if items[i] == target:
            count += 1
            if first_index == -1:
                first_index = i

    return (count, first_index)


def priority_load(items: list[object], urgent_item: object) -> list[object]:
    """Return a new list with `urgent_item` added to the front. Does not mutate the original."""
    return [urgent_item] + items