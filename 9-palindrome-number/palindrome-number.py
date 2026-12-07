class Solution:
    def isPalindrome(self, x: int) -> bool:
        
        b = str(x) [:: - 1]

        if b == str(x):
            return True
        else:
            return False
        
         