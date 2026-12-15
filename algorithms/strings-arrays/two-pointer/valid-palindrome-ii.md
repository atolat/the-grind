---
leetcode: https://leetcode.com/problems/valid-palindrome-ii/
difficulty: Easy
solved: 2026-12-14
status: revisit
---

**Approach:** Scan inward while the ends match. Matching ends can be kept: if a valid deletion removes one of them, deleting its partner in the resulting palindrome instead leaves the same palindromic interior with both original ends (and symmetrically for deleting the right endpoint). At the first mismatch, try skipping either endpoint; deleting strictly inside would leave the mismatch. After the skip, the helper checks for an ordinary palindrome with no deletions left.

**Complexity:** O(n) time: one inward scan and at most two checks of the remaining interval. O(1) extra space: index bounds only, no slices or recursion.

**Hints used:** Looked at the solution after getting stuck, then wrote this implementation. The two choices at the mismatch felt recursive, but each check is just a loop.

**Revisit:** Derive the two choices cold. Trace `abccdba` and its reverse, then explain why neither check can branch again.
