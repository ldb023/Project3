#stack implementation using python list as backing array

class Stack:
    def __init__(self):
        self._data = []
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def push(self, item):
        #push item onto top of stack
        self._data.append(item)
        self._size += 1

    def pop(self):
        #pop top item off stack and return it
        if self.is_empty():
            return None
        self._size -= 1
        return self._data.pop()

    def top(self):
        #return top item without removing
        if self.is_empty():
            return None
        return self._data[self._size - 1]

    def __len__(self):
        return self._size

    def __str__(self):
        return str(self._data)
