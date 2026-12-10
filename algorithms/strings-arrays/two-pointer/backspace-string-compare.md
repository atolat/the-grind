---
leetcode: https://leetcode.com/problems/backspace-string-compare/
difficulty: Easy
solved: 2026-12-09
status: solved
---

**Re-solve.** First accepted 2023-05-23; re-solved cold on 2026-12-09 (same
two-pointer technique, cleaner code — `next_valid` helper, no redundant
guards).

**Approach**
Two pointers from the end of each string. Walking left, count consecutive
`#`s; a letter cancels one counted backspace and is skipped, otherwise it is
the next valid character. Compare valid characters one at a time; if one
string is exhausted first, the strings are equal only if the other is too.

**Complexity**
O(M + N) time — each index moves left at most once across the whole run —
and O(1) space. Meets the follow-up.

**Revisit**
Write the stack version (O(M + N) space) from memory and say when you'd pick
it over the two-pointer scan.
