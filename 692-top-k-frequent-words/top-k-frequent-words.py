from collections import Counter
class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        count=Counter(words)
        heap=[]
        heapq.heapify(heap)
        for w,c in count.items():
            heapq.heappush(heap,(-c,w))
        return [heapq.heappop(heap)[1] for i in range (k)]