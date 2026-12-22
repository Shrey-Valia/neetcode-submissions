class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = []
        for i, n in enumerate(prices):
            if i == 0:
                min.append(n)
            elif n < min[i-1]:
                min.append(n)
            else:
                min.append(min[i-1])
        max = 0
        for i, n in enumerate(prices):
            if max < prices[i] - min[i]:
                max = prices[i] - min[i]
        return max

        