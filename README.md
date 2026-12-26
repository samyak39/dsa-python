# Sliding windows, checked exhaustively

Test two linear-time sliding window algorithms against an exhaustive reference over 3,280 short sequences.

```mermaid
flowchart LR
  A["Window problem"] --> B["Linear scan"] --> C["Exhaustive oracle"]
```

## Run the example

Use Python 3.11 or 3.12 from the repository root.

```bash
python3 windows.py
```

For `ADOBECODEBANC`, the earliest longest window with at most three distinct characters is `ADO`. The shortest window covering every letter of `ABC` is `BANC`, with half-open indices (9, 13).

## Why two pointers work

- `longest_at_most` grows the right boundary and removes items from the left until at most k distinct values remain. The earliest valid left boundary gives the longest possible window at this right boundary.
- `minimum_cover` tracks the number of missing occurrences. A negative frequency represents a surplus. Shrink until removing a required occurrence makes the window invalid.

Each boundary advances at most n times. Expected time is O(n) for the first algorithm and O(n + m) for a target of length m in the second. Auxiliary space is O(k + 1) and O(distinct target values), respectively.

The test enumerates every sequence of length zero through seven over a three-symbol alphabet, compares against every candidate slice, and checks ties, duplicate requirements, empty inputs and Unicode.

## Example output

```text
(0, 3) ADO
(9, 13) BANC
```

## Run tests

```bash
python3 -m unittest discover -v
```
