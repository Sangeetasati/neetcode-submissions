class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left = 0
        right = 1
        while(right < len(prices)):
            summ = prices[right] - prices[left]
            if summ < 0:
                left += 1 
                right = left+1
            else:
                right += 1

            max_profit = max(max_profit, summ)

        return max_profit
    
        




