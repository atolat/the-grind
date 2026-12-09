---
leetcode: https://leetcode.com/problems/sort-colors/
difficulty: Medium
solved: 2026-12-08
status: solved
---

## Approach
One pass, three zones, sentinel boundaries: indices `0..low` are 0s,
`low+1..scan-1` are 1s, `high..n-1` are 2s, with `low = -1` and `high = n`
initially — the zones are defined by the boundary pointers themselves, so no
offset bookkeeping before each swap. `0` → grow the 0-zone, swap into
`low + 1`, advance `scan`; `1` → advance; `2` → swap into `high - 1` and do
**not** advance `scan` (the element swapped in from the unscanned region is
still unclassified).

## Complexity
O(n) time, one pass. O(1) extra space, in-place.

## Re-solve
2026-12-08: re-solved (the 2023 version is on file: `i <= high` with
`low = 0, high = n - 1`). This version uses sentinel bounds (`low = -1`,
`high = n`, loop `scan < high`) instead of in-bounds pointers. Accepted
15:57:55 PST (submission 2212721242).

## Revisit
Why is the `2` branch the only one that does not advance `scan`? Trace what
each swap brings into the `scan` position — the 0-swap always brings in a 1,
the 2-swap brings in an unclassified element.
