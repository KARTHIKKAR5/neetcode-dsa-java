#import math
import heapq
class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        self.heap=gifts
        heapq.heapify_max(self.heap)
        for i in range (k):
            pile=heapq.heappop_max(self.heap)
            remaining= int(pile**0.5)
            heapq.heappush_max(self.heap,remaining)
        return sum(self.heap)