---
leetcode: https://leetcode.com/problems/min-stack/
difficulty: Medium
solved: 2026-12-03
status: solved
---

## Approach

Keep a second stack of **running minimums** alongside the values. On every
push, append `min(value, mins[-1])` — so `mins[i]` is always the smallest
value in `stack[0..i]`. Because a minimum is pushed on *every* operation
(not only when it changes), the two stacks stay the same height and `pop`
just pops both. `getMin` is `mins[-1]`.

The original used a `float('inf')` sentinel at the bottom of `mins` to
avoid an emptiness check in `push`. It works, but it makes `mins` a list
of `int | float` and `getMin` then returns a `float` from a method
annotated `-> int` (Pyright flags it). A plain `if self.mins` check costs
one comparison and keeps the types honest.

## Complexity

- `push`, `pop`, `top`, `getMin` — O(1) worst case, no amortization needed.
- Space — O(n) values + O(n) minimums.

## Mistakes

None algorithmically — correct and O(1) first try, ~10 min.

Structure needed cleaning: the original packed both stacks into a single
list (`self.min_stack = [[...], [...]]`) addressed by index 0 and 1, with
the container named after only one of its two halves. It also carried a
sentinel on the *values* stack, which nothing reads, and that forced
`!= float('inf')` guards in `top`/`getMin` returning `None` from methods
annotated `-> int`. Now two named attributes, no sentinels, a redundant
double-length guard in `pop` removed, and the `if/else` in push collapsed
to `min(...)`.

## Hints used

None. Constraint (O(1) `getMin`) and a nudge to think about duplicate
minimums were given up front; the solution was his own.

## Revisit

- **Duplicates were sidestepped, not solved.** Pushing a minimum on every
  operation is immune to them. The trap lives in the space-optimised
  variant, where `mins` is only appended when the value is a new minimum:
  there the comparison must be `<=`, not `<`, or duplicate minimums get
  dropped and `getMin` breaks after a pop. Try that version cold.
- Re-solve of a 2024 attempt (previously `Min-Stack.py`) that used the same
  two-stack idea but tracked `self.size` manually and indexed with
  `self.stack[self.size - 1]` instead of `[-1]`.
