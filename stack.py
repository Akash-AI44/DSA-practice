class stack:

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()

    def peek(self):
        if not self.is_empty():
            return self.items[-1]

    def is_empty(self):
        return self.size() == 0

    def size(self):
        return len(self.items)


s = stack()

s.push(10)
s.push(20)
s.push(5)

print(s.items)

print(s.pop())
print(s.items)
print(s.peek())
