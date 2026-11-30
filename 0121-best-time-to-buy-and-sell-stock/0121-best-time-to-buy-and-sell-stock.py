class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """

        # find best day to sell (largest profit)
        # find best day to buy (lowest cost)

        l, r = 0, 1
        curProfit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                curProfit = max(prices[r] - prices[l], curProfit)
            else: 
                l = r
            r += 1

        return curProfit

                

        