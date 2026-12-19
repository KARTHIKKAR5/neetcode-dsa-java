from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        heap=[]
        heapq.heapify_max(heap)
        for n,c in counts.items():
            heapq.heappush_max(heap,(c,n))
        return [heapq.heappop_max(heap)[1] for i in range(k)]