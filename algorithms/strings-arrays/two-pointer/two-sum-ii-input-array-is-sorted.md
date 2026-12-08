---
leetcode: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
difficulty: Medium
solved: 2026-12-07
status: solved
---

## Approach

Two pointers at the ends. Sum too small: advance `start`, because with the array sorted it is too small even paired with the largest remaining element, so it can never be part of the pair. Sum too large: step `end` down for the symmetric reason. Return 1-based indices. The `<=` lets the pointers meet on one index, but with a guaranteed unique pair the match happens before they meet, so the trailing `[-1, -1]` is unreachable under the contract.

## Complexity

O(n) time — every iteration moves a pointer inward and each pointer moves at most n times; O(1) space, which meets the constant-extra-space requirement.

## Revisit

Say in one sentence why a discarded endpoint can never be part of the valid pair — that is the whole correctness argument. Then contrast with LC15 (unsorted), which needs a hashmap.
