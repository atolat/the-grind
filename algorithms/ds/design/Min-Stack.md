---
leetcode: https://leetcode.com/problems/min-stack/
difficulty: Medium
solved: 2026-12-03
status: solved
---

## Approach
Two parallel lists seeded with `inf`: `min_stack[0]` holds the values, `min_stack[1]`
holds the running minimum — every push appends `min(value, previous min)` to the second
list. `pop()` removes the last element of both, so the current min is always the last
element of `min_stack[1]`. Minor: the double `len(...) > 1` check in `pop()` is redundant
(the two lists are always the same length) and the constraints already guarantee
non-empty calls.

## Complexity
O(1) time for push/pop/top/getMin; O(n) auxiliary space — optimal for this problem.

## Re-solve
Re-solved 2026-12-03. The first solve was from 2024 (explicit `size` counter, `del`
at index, `min()` call in push). 2026 version drops the counter and uses append/pop
directly.
