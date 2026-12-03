---
leetcode: https://leetcode.com/problems/implement-queue-using-stacks/
difficulty: Easy
solved: 2026-12-03
status: solved
---

## Approach

Two stacks: `push` only ever appends to `in_stack`. `pop`/`peek` flush
everything except the oldest element into `out_stack`, take the head, then
re-fill `in_stack` from `out_stack` to restore the invariant (all live
elements sit in `in_stack`). `empty` checks both stacks.

## Complexity

Correct, but O(n) per `pop`/`peek` — every call round-trips the whole queue.
Doesn't meet the follow-up (O(1) amortized per operation).

## Revisit

Lazy transfer: only move elements `in_stack` → `out_stack` when `out_stack`
is empty; `pop`/`peek` come off the top of `out_stack`. Each element moves at
most twice, so every operation is O(1) amortized — that's the version to
offer in an interview.
