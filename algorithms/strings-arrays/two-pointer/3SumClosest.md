---
leetcode: https://leetcode.com/problems/3sum-closest/
difficulty: Medium
solved: 2026-12-08
status: solved
---

## Approach
Sort, then for each fixed element `i`, run a two-pointer scan on the rest
(`start = i + 1`, `end = n - 1`) tracking the closest sum in `min_diff`.
Movement rule: if the sum is below target, only moving `start` right can raise
it (moving `end` left lowers it further), and symmetrically for above target —
exactly one pointer moves per step (`_sum <= target → start += 1`, else
`end -= 1`; the early-exit `== target` branch is commented out — a 0 diff is
the best possible, so the record already happened) and the current sum is
always recorded against `min_diff` before the move. No duplicate-skipping needed here: the
answer is the *closest sum*, not a list of triplets, so revisiting equal values
can only repeat sums, never hide the optimum. (The prompt's "exactly one
solution" only rules out ties at the optimum.)

## Complexity
O(n^2) time: O(n log n) sort + O(n) two-pointer pass per fixed element.
O(1) extra space besides the sort.

## Re-solve
2026-12-08: re-solved (the 2024-era version had an early `return` on exact
match plus duplicate-`i` skipping; this version drops both and uses an
explicit `min_diff`/`result` tracker with the closest update happening before
the pointer moves). Three pushes arrived that afternoon: 15:41:15 with an
explicit `== target` branch (both pointers move), 15:41:40 with it commented
out — the latter is the accepted run (submission 2212718173, accepted
15:41:38 PST), so the file keeps it. The 15:58:11 push (5f14884) arrived
truncated — the `while` body and the final return were missing — it was not a
valid submission and was discarded.

## Revisit
Cold variant: add an early exit — if the global min ever reaches 0 you can
stop immediately (the `== target` branch only skips a pair today).
Also: why does this need no dedup that 3Sum (LC 15) does, while the outer
loop still does `n` full scans instead of breaking at `nums[i] > 0`?
