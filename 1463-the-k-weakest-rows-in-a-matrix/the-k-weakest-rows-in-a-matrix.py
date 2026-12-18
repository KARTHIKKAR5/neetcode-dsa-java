import heapq
class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        self.h=[]
        heapq.heapify(self.h)
        for r, row in enumerate(mat):
            strength=sum(row)
            heapq.heappush(self.h,(strength,r))
        return [heapq.heappop(self.h)[1] for i in range(k)]

        