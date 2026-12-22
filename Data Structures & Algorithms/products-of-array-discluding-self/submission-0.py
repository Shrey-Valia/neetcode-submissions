class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zero = 0
        for i, n in enumerate(nums):
            if n == 0:
                zero += 1
            else:
                total *= n
        output = []
        for i, n in enumerate(nums):
            if zero == 0:
                output.append(int(total/n))
            elif zero == 1 and n == 0:
                output.append(int(total))
            else:
                output.append(0)

        return output