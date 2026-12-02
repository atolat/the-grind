---
leetcode: https://leetcode.com/problems/longest-substring-without-repeating-characters/
difficulty: Medium
solved: 2026-12-02
status: solved
---

## Approach

Sliding window with a char-count map. Key invariant: the window
`[start, end]` has all-unique chars iff `len(hmap) == end - start + 1`
(distinct chars == window length). On each step expand with `end`; while the
window has a duplicate (`len(hmap) < window length`) shrink from `start`,
decrementing counts and dropping zeros. Track the max window length.

Re-solve of LC3 — solved it twice before in 2024 with the index-map variant
(`start = max(start, index_map[end_char] + 1)`, see
`longest-substring-without-repeating.py`); this time used the count-map
invariant instead, no index bookkeeping.

## Complexity

Time O(n) — each index enters and leaves the window at most once.
Space O(min(n, |Σ|)) — the count map holds at most the distinct chars.

## Revisit

Optional: fixed-size window variant `find-all-anagrams-in-string`, and
`minimum-window-substring` (shrink on match, not on duplicate).
