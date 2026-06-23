from collections import deque


class Queue:

    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()

    def front(self):
        if not self.is_empty():
            return self.items[0]

    def is_empty(self):
        return self.size() == 0

    def size(self):
        return len(self.items)


s = Queue()

s.enqueue(10)
s.enqueue(20)
s.enqueue(5)

print(s.items)

print(s.dequeue())

print(s.front())

print(s.size())
