class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """

        l, r = 0, 1
        cur = 0

        while r < len(prices):
            if prices[l] < prices[r]:                  # could be a buy lets find profit
                cur = max(prices[r] - prices[l], cur)  
            else:
                l = r    # if l is greater than meaning move l because we need to find a different buy
            r += 1
        
        return cur




        