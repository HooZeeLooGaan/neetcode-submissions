from collections import deque

class MyStack:

    def __init__(self):
        self.queue = deque()        

    def push(self, x: int) -> None:
        self.queue.append(x)
        return

    def pop(self) -> int:
        if not self.queue:
            return 0
        return self.queue.pop()

    def top(self) -> int:
        return self.queue[-1]

    def empty(self) -> bool:
        return False if self.queue else True
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()