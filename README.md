# Harbor Rescue Inventory

A Python inventory system for a harbor rescue team. Each boat stores its supplies in a list, and helper functions inspect or update those lists. The assignment practices list indexing, slicing, searching, Big-O reasoning, and boundary-condition thinking.

## Approach

- `mission_snapshot`: Returns `(items[0], items[-1])` — the first and last item. Empty list returns `(None, None)`.
- `cargo_window`: Validates bounds, then uses slicing `items[start:start+size]`. Invalid start or size returns `[]`.
- `first_supply_index`: Linear scan from index 0, returns first match or `-1` if not found.
- `supply_report`: Single linear scan counting matches and tracking the first index. Returns `(0, -1)` if absent.
- `priority_load`: Creates a new list with `[urgent_item] + items` — prepending via concatenation.

## Complexity reasoning

| Function | Time complexity | Why |
|---|---|---|
| `mission_snapshot` | O(1) | Indexing into a list by position is constant time. |
| `cargo_window` | O(k) | Slicing copies up to `size` elements, proportional to the slice length. |
| `first_supply_index` | O(n) | In the worst case (target missing or at end), every element is examined once. |
| `supply_report` | O(n) | One pass through all elements to count and track first index. |
| `priority_load` | O(n) | `[urgent_item] + items` constructs a new list, copying all `n` existing elements. |

## Edge-case checklist

- [x] empty list
- [x] one-item list
- [x] target missing
- [x] repeated values
- [x] slice goes past end
- [x] size is zero
- [x] size is negative
- [x] original list unchanged in `priority_load`

## Assistance / Sources

- **Python docs** (`list`, slicing): Reference for list concatenation and slice behavior.
