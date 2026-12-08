---
leetcode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
difficulty: Easy
solved: 2026-12-07
status: solved
---

**Re-solve.** Replaces the May 2023 two-pointer version in this file; the newer k-parameterized read/write solution below is the one to study.

## Approach

Read/write pointers. `write` is where the next kept value lands; a value is kept if it is the first one (`write < k`) or different from the last kept value (`nums[write - k]`). Everything beyond `write` is ignored.

## Complexity

O(n) time in one pass; O(1) extra space.

## Revisit

LC80 Remove Duplicates II: keep the `k` parameter, set `k = 2`, and re-derive why the comparison target becomes `nums[write - k]`.
