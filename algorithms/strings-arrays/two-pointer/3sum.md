---
leetcode: https://leetcode.com/problems/3sum/
difficulty: Medium
solved: 2026-12-08
status: solved
---

## Approach
Sort once, then fix the first element `i` and close two pointers (`start = i + 1`,
`end = n - 1`) in on the pair that sums to `-nums[i]`. Skip duplicate values at both
levels — the outer `i` (`nums[i-1] == nums[i]`) and the inner `start`/`end` after a
match — or the same triplet gets emitted more than once. Early-break: once
`nums[i] > 0` no valid triplet can form, since the array is sorted and everything
remaining is positive.

## Complexity
O(n^2) time: sort O(n log n) + one O(n) two-pointer scan per first element.
O(1) extra space (ignoring the output).

## Revisit
**Recall: Why move both pointers after a match?** With `a` fixed and
`a + b + c == 0`, keeping `b` and moving the right pointer inward either repeats
`c` (same triplet) or decreases it (sum below zero). Keeping `c` and moving the
left pointer inward either repeats `b` or increases it (sum above zero). So any
new triplet for this `a` must change both values, and moving both pointers is safe.

4Sum (LC 18) generalizes this to a nested loop over two fixed elements plus the
two-pointer inner scan. 3Sum Closest and 3Sum Smaller are already filed here as
near-variants.

## Re-solve
2026-12-08: re-solved from a cleaner typed draft and added the `nums[i] > 0`
early-break. Replaces the earlier version in this folder.
