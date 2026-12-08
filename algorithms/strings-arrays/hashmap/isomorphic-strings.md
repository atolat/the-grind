---
leetcode: https://leetcode.com/problems/isomorphic-strings/
difficulty: Easy
solved: 2026-12-08
status: solved
---

**Approach**: one left-to-right pass with two maps, `s→t` and `t→s`. If a character already has a mapping it must match the current one, otherwise record the new mapping. Both directions are needed because the mapping is one-to-one: `s="aa", t="ab"` only fails on the reverse map. The length guard is redundant under the constraint `t.length == s.length`, but harmless.

**Complexity**: O(n) time, single pass. Space O(1) — each map holds at most one entry per distinct ASCII character.

**Re-solve**: re-solved 2026-12-08, replacing the 2024 LeetHub import of the same problem at the old top-level path.

**Revisit**: can you do it with a single map? Try the canonical form: map each string to its first-occurrence pattern (first new char → 0, next new → 1, ...) and compare the two patterns.
