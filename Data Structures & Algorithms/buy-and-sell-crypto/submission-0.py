class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        lowest = prices[0]
        right = 1
        max_pro = 0
        while right < len(prices):
            if lowest > prices[right]:
                lowest = prices[right]
            else:
                diff = prices[right] - lowest
                max_pro = max(max_pro, diff)
            right += 1
        return max_pro

        