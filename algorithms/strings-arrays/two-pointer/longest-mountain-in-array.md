---
leetcode: https://leetcode.com/problems/longest-mountain-in-array/
difficulty: Medium
solved: 2026-12-14
status: solved
---

## Approach

Every mountain has exactly one peak, so find the peak first, then measure.
Scan each `i`; when `arr[i-1] < arr[i] > arr[i+1]` (a valid peak — strict on
both sides, and `i > 0` plus the loop bound `len(arr) - 1` keep the neighbors
in range), walk `left` back down the strictly increasing side and `right`
forward down the strictly decreasing side. Because the peak test guarantees at
least one step on each side, every measured subarray is a real mountain, and
the answer is `max(right - left + 1)`.

The trap this avoids: expanding from every index would count flat/one-sided
runs; expanding only from verified peaks makes the length check automatic.

## Complexity

O(n) time, O(1) space — meets the one-pass / O(1)-space follow-up. The walks
never overlap: between any two peaks there is a descent, which stops the
earlier peak's left-walk before it can reach the later peak, and symmetrically
for right-walks. So each adjacent pair is walked at most once per direction.
Verified by instrumentation on n = 10⁴: total inner-loop steps ≤ n.

## Revisit

- Why do left-walks from different peaks never overlap? Draw two adjacent peaks
  and label the descent between them; justify in one sentence before re-reading
  the code.
- Variant: one-pass state machine (track current up-run length and down-run
  length, answer = up + down + 1 when transitioning down). Can you derive it
  without the backward left-walk?
