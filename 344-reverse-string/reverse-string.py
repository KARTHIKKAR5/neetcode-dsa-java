class Solution:
    def reverseString(self, s: list[str]) -> None:

        left = 0 
        rght = len(s) - 1 

        while left < rght:

            s[left], s[rght] = s[rght], s[left]

            left+=1
            rght -=1






