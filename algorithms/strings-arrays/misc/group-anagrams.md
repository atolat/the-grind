---
leetcode: https://leetcode.com/problems/group-anagrams/
difficulty: Medium
solved: 2026-12-06
status: solved
---

**Approach.** Use an immutable tuple of 26 letter counts as the dictionary key. Two lowercase strings have the same signature exactly when every letter occurs the same number of times.

**Complexity.** O(n + C) expected time for n strings and C total characters; initializing and hashing each 26-entry key is constant work per string. O(n) auxiliary space in the worst case (one signature per group).
