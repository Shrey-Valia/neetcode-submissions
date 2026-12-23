class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:                    # 1. found it?
                return mid
                
            if nums[l] <= nums[mid]:                   # 2. which half is sorted?
                if nums[l] <= target < nums[mid]:      # 3. is the target inside it?
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1