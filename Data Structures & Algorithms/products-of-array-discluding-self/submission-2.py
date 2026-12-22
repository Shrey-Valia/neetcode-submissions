class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # total = 1
        # zero = 0
        # for i, n in enumerate(nums):
        #     if n == 0:
        #         zero += 1
        #     else:
        #         total *= n
        # output = []
        # for i, n in enumerate(nums):
        #     if zero == 0:
        #         output.append(int(total/n))
        #     elif zero == 1 and n == 0:
        #         output.append(int(total))
        #     else:
        #         output.append(0)

        # return output

        output = []
        total = 1
        for i,n in enumerate(nums):
            output.append(total)
            total *= n
        total = 1
        start = -1
        for i in range(len(nums)):
            output[start] *= total
            total *= nums[start]
            start -= 1

        return output