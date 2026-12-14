from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count=defaultdict(int)
        for i,n in enumerate(nums):
            count[n]=i
            
        for i,n in enumerate(nums):
            d=target-n
            if d in count and count[d]!=i:
                return [i, count[d]]
        return []

        

     
             