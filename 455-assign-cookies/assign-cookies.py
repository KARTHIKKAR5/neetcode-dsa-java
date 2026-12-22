class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        c=k=0
        while c<len(s) and k<len(g):
            if s[c]>=g[k]:
                k+=1
            c+=1
        return k