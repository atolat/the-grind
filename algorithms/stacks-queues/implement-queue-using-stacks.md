---
leetcode: https://leetcode.com/problems/implement-queue-using-stacks/
difficulty: Easy
solved: 2026-12-03
status: solved
---

## Approach

Two stacks with **lazy transfer**. `push` always appends to `in_stack`.
`pop`/`peek` call `_shift`, which moves everything across to `out_stack`
**only when `out_stack` is empty** — popping `in_stack` into `out_stack`
reverses it, so the oldest element lands on top. Both reads then come
straight off the top of `out_stack`.

The invariant: the queue is `out_stack` read top-down, followed by
`in_stack` read bottom-up. Nothing ever moves back.

The condition guarding the transfer is the whole problem. Shifting while
`out_stack` still holds elements interleaves old and new and silently
breaks FIFO — and small test cases still pass.

## Complexity

- `push`, `empty` — O(1) worst case.
- `pop`, `peek` — **O(1) amortized**, O(n) worst case.
- Space — O(n).

Why amortized and not worst case: a single element is moved exactly
twice in its whole lifetime — once into `in_stack`, once across to
`out_stack` — and never again. So *n* operations cost at most *2n* moves.
An individual `pop` that triggers a transfer is O(n), but it pays off
every element it moves, so the average over any sequence is constant.

## Mistakes

First attempt (~10 min) was correct but **O(n) per operation**: it drained
`in_stack` into `out_stack` and then *refilled `in_stack`* on every single
`pop` and `peek`, throwing away the work each time. The elements sitting in
`out_stack` were already in queue order — restoring them was the bug.

Second attempt kept the lazy transfer but left `pop` and `peek` inconsistent
(`pop` moved `n-1` and took the last item off `in_stack`; `peek` moved all
`n` and read `out_stack[-1]`). Both were correct, but two mental models in
one class. The accepted submission still had that split plus dead
commented-out code; this file is the tidied version with a single `_shift`
helper.

## Hints used

Constraint (amortized O(1)) was stated up front, before any attempt. After
attempt 1, pointed at the refill loop and asked what was true about
`out_stack` just before it ran — not given the answer.

## Revisit

- Still owed: say the amortized-vs-worst-case argument out loud, unprompted.
- Variant to try cold: LC225 Implement Stack using Queues (the mirror, and
  the amortization does *not* work out the same way).
- Pairs with LC155 Min Stack as a design warm-up set.
