class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        count = 1
        max_count = 0
        for i, n in enumerate(nums):
            if n-nums[i-1] == 1:
                count += 1
            else:
                count = 1

            if max_count < count:
                max_count = count
        print(nums)
        return max_count