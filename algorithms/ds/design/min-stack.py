class MinStack:
    """Stack with O(1) minimum, backed by a parallel stack of running minimums.

    mins[i] holds the smallest value in stack[0..i]. When the pushed value
    isn't a new minimum the current minimum is pushed again, so the two
    stacks always have equal height and pop simply pops both.

    The float('inf') sentinel on mins saves an emptiness check in push; the
    values stack needs no sentinel because nothing ever reads past its top.
    """

    def __init__(self):
        self.stack = []
        self.mins = [float("inf")]

    def push(self, value: int) -> None:
        self.stack.append(value)
        self.mins.append(min(value, self.mins[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
