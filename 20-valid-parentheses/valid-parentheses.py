class Solution(object):
    def isValid(self, s):

        
        mapping={']':'[',')':'(','}':'{'}
        stk=[]
        for char in s:
            if char in mapping:
                top= stk.pop() if len(stk)>0 else '#'
                if top != mapping[char]:
                    return False
            else:
                stk.append(char)
        return len(stk)==0 