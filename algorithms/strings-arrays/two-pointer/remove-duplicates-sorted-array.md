---
leetcode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
difficulty: Easy
solved: 2026-12-10
status: solved
---

**Re-solve (cold, no notes) — 3rd pass.** May 2023 two-pointer → Dec 7 k-parameterized `if` → Dec 10 cold recall. The k-parameterized invariant was reproduced from memory; the accepted code differs only in `if` → `while`, which is functionally identical for `k = 1`.

## Approach

Read/write pointers. `write` is where the next kept value lands; a value is kept if it is the first one (`write < k`) or different from the last kept value (`nums[write - k]`). Everything beyond `write` is ignored. For `k = 1` each read writes at most once, so `if` and `while` behave identically.

## Complexity

O(n) time in one pass; O(1) extra space.

## Revisit

LC80 Remove Duplicates II: keep the `k` parameter, set `k = 2`, and re-derive why the comparison target becomes `nums[write - k]`.
