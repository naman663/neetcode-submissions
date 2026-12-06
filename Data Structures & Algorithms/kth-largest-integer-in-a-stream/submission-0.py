import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.min_heap = nums

        # heapify min_heap
        heapq.heapify(self.min_heap)

        # only keep k largest nums
        while len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)


    def add(self, val: int) -> int:
        # add value
        heapq.heappush(self.min_heap, val)
        # pop until k size
        while len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)

        # kth element is at root
        return self.min_heap[0]