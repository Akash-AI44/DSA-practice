from __future__ import annotations
from typing import Optional


class Node:

    def __init__(self, value: int) -> None:
        # store value and allow next to be either Node or None
        self.value = value
        self.next: Optional[Node] = None


a = Node(1)
b = Node(2)
c = Node(3)

print(c.value)

a.next = b
b.next = c

print(c.next)
print(b.next)
print(a.next)
print(a)
print(b)
print(c)
