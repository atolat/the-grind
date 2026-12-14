---
leetcode: https://leetcode.com/problems/linked-list-cycle/
difficulty: Easy
solved: 2024-07-16
status: solved
---

Solved 2024-07-16 (inbox backfill filed 2026-12-02). First accepted attempt used a
hash set of visited nodes (48 ms, O(n) space); ~12 minutes later re-solved with
Floyd's two pointers after the O(1)-memory follow-up (43 ms, 72.13%).

**Approach** — slow and fast pointers from the head; fast takes two steps per
iteration. In a cycle they must meet; in a finite list fast walks off the end.
`while fast and fast.next` is what lets one loop cover both cases.

**Complexity** — O(n) time, O(1) space. Meets the follow-up.

**Re-solves:** 1

**Revisit** — 142 (find the cycle entry) and 287 (find the duplicate number)
reuse the same pointer arithmetic.
