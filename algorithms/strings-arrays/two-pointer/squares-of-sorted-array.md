---
leetcode: https://leetcode.com/problems/squares-of-a-sorted-array/
difficulty: Easy
solved: 2026-12-07
status: solved
---

**Approach**
Two pointers at the two ends; largest square always comes from whichever end is
farther from zero, so fill the result backwards. No binary search for the
sign boundary needed — the comparison between the two live ends does that
work for free.

**Complexity**
O(n) time, O(n) space. Meets the follow-up (square-then-sort is O(n log n)).

**Revisit**
Re-solved 2026-12-07; the 2023 version found the zero boundary with binary
search, then merged from both sides — two loops doing what one end-comparison
loop does.
