---
leetcode: https://leetcode.com/problems/contains-duplicate/
difficulty: Easy
solved: 2026-12-07
status: solved
---

## Approach

One pass with a set of seen values. The first time a value is seen it cannot be a duplicate, so add it; the second time is the answer.

## Complexity

Expected O(n) time (set membership is average O(1)), O(n) space for the set.

## Mistakes

First attempt (16:20): sorted the array and scanned adjacent elements — O(n log n) time and it mutates the input. Replaced with the set pass two minutes later.
