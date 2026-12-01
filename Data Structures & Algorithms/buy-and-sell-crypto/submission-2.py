class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max = 0
        # for i in range(len(prices)):
        #     for j in range(i+1, len(prices)):

        #         if prices[j] > prices[i]:
        #             profit = prices[j] - prices[i]
        #             if profit > max:
        #                 max = profit
        # return max

        min = prices[0]
        for i in range(1,len(prices)):
            if prices[i] < min:
                min = prices[i]
            else:
                profit = prices[i] - min
                if profit > max:
                    max = profit
        return max

