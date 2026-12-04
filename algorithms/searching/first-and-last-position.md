---
leetcode: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
difficulty: Medium
solved: 2026-12-04
status: solved
---

## Approach

Run two inclusive binary searches. The first partitions `< target` from `>= target`: at termination `lo` is the first index in the right zone. If it is out of bounds or not an exact match, return `[-1, -1]`. The second partitions `<= target` from `> target`: `lo` lands at the first index in the right zone and `hi == lo - 1` is the last occurrence because the first pass proved the target exists.

## Complexity

O(log n) time for two binary searches; O(1) extra space.

## Mistakes

The first-pass comment blurred the roles of the crossed pointers: `lo` is the first `>= target`, while `hi` is the last `< target` (or `-1`). The final equality check is redundant once the first pass establishes a match.

## Revisit

Trace the crossed pointers on an all-target array and a target greater than every element. Explain why the lower-bound check handles empty input without a separate guard.
