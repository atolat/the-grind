---
leetcode: https://leetcode.com/problems/container-with-most-water/
difficulty: Medium
solved: 2026-12-14
status: solved
---

## Approach

Two pointers at the ends. The area is `min(height[start], height[end]) * (end - start)`,
so the shorter line caps the height: stepping the *taller* pointer inward only shrinks
the width, which can never beat the area just recorded. Only the shorter side can move
to expose a taller line and grow the area. Each step: record the area, then advance the
pointer on the shorter side (on a tie, either is safe — the code steps `end`). Repeat
until the pointers meet.

Re-solve: first accepted 2021-01-25 (old Python-2 `sys.maxint` version, filed as
`lc - 11`); re-did it 2026-12-14 with this Python-3 two-pointer.

## Complexity

O(n) time — every iteration moves one pointer inward, at most `n` steps total; O(1) space.

## Revisit

- State in one sentence why only the shorter pointer may be advanced — that is the whole
  correctness argument.
- Why does a tie (`height[start] == height[end]`) lose nothing by moving either side?
