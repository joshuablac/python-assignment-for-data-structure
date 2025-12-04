class ArrayStack:
    def __init__(self): self.data = []
    def push(self, x): self.data.append(x)
    def pop(self): return None if not self.data else self.data.pop()
    def peek(self): return None if not self.data else self.data[-1]
    def is_empty(self): return len(self.data) == 0

# Sample
s = ArrayStack()
s.push(10)
s.push(20)
print(s.pop())   # 20
print(s.peek())

# stack
class Node:
    def __init__(self, v):
        self.v = v
        self.next = None

class LinkedStack:
    def __init__(self): self.top = None
    def push(self, x):
        n = Node(x); n.next = self.top; self.top = n
    def pop(self):
        if not self.top: return None
        v = self.top.v; self.top = self.top.next; return v
    def peek(self): return None if not self.top else self.top.v

# Sample
q = []
q.append(10)     # enqueue
x = q.pop(0)     # dequeue -> O(n) because shift of all elements
ls = LinkedStack()
ls.push('a')
ls.push('b')
print(ls.pop())  # -> b
print(ls.peek()) # -> a


class QueueNode:
    def __init__(self, v):
        self.v = v
        self.next = None

class LinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, x):
        node = QueueNode(x)
        if not self.rear:
            self.front = self.rear = node
            return
        self.rear.next = node
        self.rear = node

    def dequeue(self):
        if not self.front:
            raise IndexError("dequeue from empty")
        val = self.front.v
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return val
  