
from typing import List

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = Node()  # Dummy head
        self.size = 0

    # Get value at index
    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        current = self.head.next

        for i in range(index):
            current = current.next

        return current.val

    # Insert at beginning
    def insertHead(self, val: int) -> None:
        new_node = Node(val)

        new_node.next = self.head.next
        self.head.next = new_node

        self.size += 1

    # Insert at end
    def insertTail(self, val: int) -> None:
        new_node = Node(val)

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node
        self.size += 1

    # Remove node at index
    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.size:
            return False

        current = self.head

        for i in range(index):
            current = current.next

        current.next = current.next.next

        self.size -= 1
        return True

    # Return all values
    def getValues(self) -> List[int]:
        ans = []
        current = self.head.next

        while current is not None:
            ans.append(current.val)
            current = current.next

        return ans
