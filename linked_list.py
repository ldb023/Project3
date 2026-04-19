#linked list implementation for adjacency list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self._head = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def prepend(self, data):
        #add to front of list
        new_node = Node(data)
        new_node.next = self._head
        self._head = new_node
        self._size += 1

    def contains(self, data):
        #check if data is in the list
        current = self._head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def remove(self, data):
        #remove first occurrence of data
        if self._head is None:
            return

        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return

        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next

    def to_list(self):
        #return python list of all data
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        items = self.to_list()
        return " -> ".join(str(item) for item in items) + " -> None"

    def __iter__(self):
        current = self._head
        while current is not None:
            yield current.data
            current = current.next
