class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        left = 0 
        rght = len(numbers) - 1
        while left < rght:
            curr_sum= numbers[left] + numbers[rght]
            if curr_sum == target :
                return [left+1,rght+1]
            elif curr_sum < target:
                left+=1
            else:
                rght-=1

        
        