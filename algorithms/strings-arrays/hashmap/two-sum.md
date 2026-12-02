---
leetcode: https://leetcode.com/problems/two-sum/
difficulty: Easy
solved: 2026-12-02
status: solved
---

Re-solve. First accepted solve came in with the 2024 LeetHub backfill
(`strings-arrays/two-pointer/two-sum.py`, older variant also at
`sorting/two_sum.py`).

## Approach
Single pass: keep a value → index map. For each element, look up the
complement `target - nums[i]` **before** inserting the current value, so an
element can never pair with itself. Return `[i, hmap[compl]]` on hit.

## Complexity
O(n) time, O(n) space.
