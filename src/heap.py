class MaxHeap:
    def __init__(self):
        self.heap = []

    def push(self, item):
        self.heap.append(item)
        self._up(len(self.heap)-1)

    def pop(self):
        if not self.heap:
            return None
        self._swap(0, len(self.heap)-1)
        item = self.heap.pop()
        self._down(0)
        return item

    def peek(self):
        return self.heap[0] if self.heap else None

    def is_empty(self):
        return len(self.heap) == 0

    def _up(self, i):
        p = (i-1)//2
        if i > 0 and self.heap[i]['priority'] > self.heap[p]['priority']:
            self._swap(i, p)
            self._up(p)

    def _down(self, i):
        l, r = 2*i+1, 2*i+2
        largest = i
        if l < len(self.heap) and self.heap[l]['priority'] > self.heap[largest]['priority']:
            largest = l
        if r < len(self.heap) and self.heap[r]['priority'] > self.heap[largest]['priority']:
            largest = r
        if largest != i:
            self._swap(i, largest)
            self._down(largest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

