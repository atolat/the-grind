class MyQueue:
    """FIFO queue backed by two LIFO stacks, using lazy transfer.

    in_stack  - freshly pushed elements, newest on top
    out_stack - elements already reversed into queue order, oldest on top

    The queue is the concatenation of out_stack (top first) and in_stack
    (bottom first). Elements only ever move in_stack -> out_stack, and only
    when out_stack has been drained.
    """

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def _shift(self) -> None:
        # Refill only once out_stack is exhausted. Popping in_stack into
        # out_stack reverses it, so the oldest element ends up on top.
        # Shifting early would interleave old and new elements and break FIFO.
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        self._shift()
        return self.out_stack.pop()

    def peek(self) -> int:
        self._shift()
        return self.out_stack[-1]

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
