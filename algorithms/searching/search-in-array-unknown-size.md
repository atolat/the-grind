---
leetcode: https://leetcode.com/problems/search-in-a-sorted-array-of-unknown-size/
difficulty: Medium
solved: 2026-12-03
status: solved
---

## Approach

Probe indices `1, 2, 4, ...` until `reader.get(hi) >= target`, then binary-search the inclusive interval `[hi // 2, hi]`. If `hi > 1`, the previous probe was below the target, so no earlier index can match. If `hi == 1`, the interval starts at index `0`, so a separate index-zero check isn't needed.

The out-of-bounds sentinel is larger than every legal target. It stops doubling and sends binary search left, but can never be mistaken for a match.

## Complexity

O(log n) time / reader calls and O(1) extra space. Doubling reaches an upper bound in O(log n) probes, and binary search on that interval takes O(log n) more calls.

## Hints used

The prompt pointed out the missing upper bound and the sentinel; the doubling strategy was not given.

## Revisit

Explain why `hi // 2` is safe in both cases: when an earlier probe ran and when the first probe already stopped the loop. Trace a singleton hit and a target beyond the last value.
