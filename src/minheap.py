class MinHeap:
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

    def is_empty(self):
        return len(self.heap) == 0

    def _up(self, i):
        p = (i-1)//2
        if i > 0 and self.heap[i][0] < self.heap[p][0]:
            self._swap(i, p)
            self._up(p)

    def _down(self, i):
        l, r = 2*i+1, 2*i+2
        smallest = i
        if l < len(self.heap) and self.heap[l][0] < self.heap[smallest][0]:
            smallest = l
        if r < len(self.heap) and self.heap[r][0] < self.heap[smallest][0]:
            smallest = r
        if smallest != i:
            self._swap(i, smallest)
            self._down(smallest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

