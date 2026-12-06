---
leetcode: https://leetcode.com/problems/find-peak-element/
difficulty: Medium
solved: 2026-12-06
status: solved
---

**Approach.** Check both endpoints first. For the remaining closed interval, the left boundary rises into the interval and the right boundary falls out of it, so there is a peak inside. If `mid` is not a peak, move toward a larger neighbor; this preserves the corresponding boundary condition.

**Complexity.** O(log n) time because each step discards roughly half the interval; O(1) extra space.

**Revisit.** Compare an inclusive loop that tests its last candidate (`start <= end`) with a convergence loop that returns its last candidate (`start < end`). Trace `[1, 2, 1]`.
