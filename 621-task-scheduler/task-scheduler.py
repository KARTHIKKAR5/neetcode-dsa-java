import heapq
from collections import Counter, deque
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        count= Counter(tasks)
        heap=list(count.values())
        heapq.heapify_max(heap)
        q=deque()
        time=0
        while heap or q:
            time+=1
            if heap:
                c=heapq.heappop_max(heap)-1
                if c>0:
                    q.append((c,time+n))
            if q and q[0][1]==time:
               heapq.heappush_max(heap,q.popleft()[0]) 
        return time