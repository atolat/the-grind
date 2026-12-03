class MinStack:

    def __init__(self):
        self.min_stack = [[float('inf')], [float('inf')]]

    def push(self, value: int) -> None:
        self.min_stack[0].append(value)
        curr_min = self.min_stack[1][-1]
        if value < curr_min:
            self.min_stack[1].append(value)
        else:
            self.min_stack[1].append(curr_min)

    def pop(self) -> None:
        if len(self.min_stack[0]) > 1 and len(self.min_stack[1]) > 1:
            self.min_stack[0].pop()
            self.min_stack[1].pop()
        
    def top(self) -> int:
        return self.min_stack[0][-1] if self.min_stack[0][-1] != float('inf') else None
        

    def getMin(self) -> int:
        return self.min_stack[1][-1] if self.min_stack[1][-1] != float('inf') else None


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()