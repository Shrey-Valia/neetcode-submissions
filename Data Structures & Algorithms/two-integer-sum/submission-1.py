class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output= []
        for i, n in enumerate(nums):
            dif = target - n
            if (dif in nums) and nums.index(dif) != i:
                return sorted([i,nums.index(dif)])
 
    