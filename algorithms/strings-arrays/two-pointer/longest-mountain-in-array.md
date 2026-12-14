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

O(n) time, O(1) space. Only verified peaks expand, and each edge belongs to at
most one successful expansion — the descent between two peaks stops the
earlier peak's right-walk at the valley, and the later peak's left-walk stops
where its own ascent begins — so total expansion work is O(n). Verified by
instrumentation on n = 10⁴: total inner-loop steps ≤ n.

It is not one-pass, though: the left-walks move backward, re-reading elements
the outer forward scan has already passed, so peak expansion revisits edges.
The forward-only variant under Revisit reads each edge exactly once, in order.

## Revisit

- Why do left-walks from different peaks never overlap? Draw two adjacent peaks
  and label the descent between them; justify in one sentence before re-reading
  the code.

### One-pass follow-up: count edges, not elements

Read each adjacent pair once. A mountain is a block of `+` edges followed by a
block of `-` edges, with at least one of each. `up` counts the ascent edges;
`down` counts the descent edges after that ascent. When both are positive, the
active mountain ends at `arr[i]` and has `up + down + 1` elements: its
starting element plus one for every edge.

```mermaid
stateDiagram-v2
    [*] --> Waiting
    Waiting --> Waiting: down or flat
    Waiting --> Climbing: up
    Climbing --> Climbing: up
    Climbing --> Descending: down (first valid mountain)
    Descending --> Descending: down (extend mountain)
    Descending --> Climbing: up (reset, then count this edge)
    Climbing --> Waiting: flat (reset)
    Descending --> Waiting: flat (reset)
```

```text
arr:    5   2   4   7   3   1   6   6   8   2
edge:     -   +   +   -   -   +   =   +   -
counts:  0,0 1,0 2,0 2,1 2,2 1,0 0,0 1,0 1,1
best:     0   0   0   4   5   5   5   5   5

Best mountain: 2 ↗ 4 ↗ 7 ↘ 3 ↘ 1  (5 elements)
```

- `5 → 2`: don't count a descent without a preceding climb.
- `1 → 6`: a rise after a fall can't extend the old mountain. Reset **before**
  counting the rise: `1` is both the old mountain's end and the new climb's
  start.
- `6 → 6`: a flat edge can't belong to a strict mountain. Clear both counters
  and count neither edge direction.

```python
class Solution:
    def longestMountain(self, arr: List[int]) -> int:
        n = len(arr)
        up = down = 0
        best = 0

        for i in range(1, n):
            # reset if flat, or if a new ascent starts after descent
            if (down > 0 and arr[i] > arr[i - 1]) or arr[i] == arr[i - 1]:
                up = down = 0

            if arr[i] > arr[i - 1]:
                up += 1
            elif arr[i] < arr[i - 1]:
                if up > 0:          # only count down if we've had an up
                    down += 1

            if up > 0 and down > 0:
                best = max(best, up + down + 1)

        return best
```

**Complexity:** `O(n)` time, `O(1)` extra space. Peak expansion is also
linear, but it revisits edges; the counters process them in order without
backtracking.

**Cold recall:** Trace `[1, 3, 2, 4, 3, 2]`. What are `(up, down)` just after
`2 → 4`, and what's the final answer? Explain why resetting *after* counting
that first rise would lose the second mountain.
