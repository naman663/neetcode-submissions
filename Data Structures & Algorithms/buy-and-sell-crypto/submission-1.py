class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # go through list up to second to last number
        # First run: if sliding window (k = 2) decreases, do nothing
        # First run: if increases, buy first number sell second number 
        # slide window up 1
        # if not none, only set buy var if num is lower 
        # only set sell var if num is higher
        # buy is first number, sell is second number in sliding window
        buy = None
        sell = None
        for i in range(0, len(prices) - 1):
            if buy is None and sell is None:
                # increasing
                if prices[i+1] > prices[i]:
                    buy = prices[i]
                    sell = prices[i+1]
            else:
                # buy low, must sell later 
                if prices[i] < buy:
                    buy = prices[i]
                    sell = prices[i+1]
                
                # sell now, bought previously
                if prices[i+1] > sell:
                    sell = prices[i+1]

                # hold if nums are equal
        
        if buy is None or sell is None:
            return 0
        else:
            return sell - buy
        



                