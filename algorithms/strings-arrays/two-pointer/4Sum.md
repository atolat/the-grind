---
leetcode: https://leetcode.com/problems/4sum/
difficulty: Medium
solved: 2026-12-10
status: solved
---

## Approach

Sort, fix the first two indices `i`, `j`, then run the two-pointer scan on the
remaining tail — the same `find_pairs` template as 3Sum. Uniqueness comes from
skipping equal values at `i`, at `j`, and around a matched `start`/`end` pair
after each hit.

The improvement over the first solve is pruning at both levels: before the
inner loop, `break` when the four smallest values from `i` already exceed
target, `continue` when `nums[i]` plus the three largest is still below it;
the same two bounds are re-checked inside the `j` loop (`nums[j+1], nums[j+2]`
as the smallest tail, `nums[n-2], nums[n-1]` as the largest — both are valid
because `j <= n-3`) so the two-pointer scan only runs when a quadruplet can
exist.

## Complexity

- Time: O(n³) worst case — two fixed indices × a linear two-pointer scan. The
  min/max bounds are O(1) checks that cut the constant, not the bound.
- Space: O(1) extra (in-place sort); the quadruplet list is output, not
  counting.

## Re-solve

First accepted 2023-04-25 (same template, no pruning — LeetCode 1095 ms).
Re-solved 2026-12-10 with the break/continue bounds at both levels — 21 ms,
91st percentile. Verified against a brute-force oracle on 3.4M cases
(exhaustive small arrays + random up to n=30, duplicates and ±10⁹ values).

## Revisit

The 2Sum → 3Sum → 4Sum → kSum ladder: say out loud which level each prune
lives at and why the `j`-level bounds are safe to use `break` (monotone in
`j`) for the min and only `continue` for the max. Variant to try cold: 4Sum II
(count quadruplets, LC 454) where counting changes the duplicate logic.
