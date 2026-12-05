---
leetcode: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
difficulty: Medium
solved: 2026-12-04
status: solved
---

## Approach

Use the fixed last element as the anchor. With distinct values, everything before the minimum is greater than the anchor, and everything from the minimum onward is at most the anchor. Find the first index in the second zone. The last element itself qualifies, so the lower bound always exists and the singleton needs no special case.

## Complexity

O(log n) time, O(1) extra space.

## Revisit

Trace a fully sorted array and a rotation whose minimum is the last element. Explain why moving `hi` left of a qualifying `mid` still recovers the boundary at `lo`.
