class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        stk=[]
        for op in operations:
            if op =='+':
                x=stk[-1]+stk[-2]
                stk.append(x)
            elif op == 'D':
                x=stk[-1]*2
                stk.append(x)
            elif op == 'C':
                stk.pop()
            else:
                stk.append(int(op))
        return sum(stk)