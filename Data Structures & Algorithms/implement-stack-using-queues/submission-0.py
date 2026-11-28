from collections import deque

class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()      

    def push(self, x: int) -> None:
        self.q1.append(x)

    def pop(self) -> int:
        if not self.q1: return
        while len(self.q1) != 1: self.q2.append(self.q1.popleft())
        temp = self.q1.popleft()
        self.q1, self.q2 = self.q2, self.q1
        return temp

    def top(self) -> int:
        while len(self.q1) != 1: self.q2.append(self.q1.popleft())
        temp = self.q1.popleft() # peek at the top
        self.q2.append(temp)
        self.q1, self.q2 = self.q2, self.q1
        return temp

    def empty(self) -> bool:
        return len(self.q1) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()