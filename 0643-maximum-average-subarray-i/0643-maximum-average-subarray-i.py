class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        
        # sliding window
        # find avg in the window of k 
        # slide window
        # keep track of max avg

        l, r = 0, k
        curSum = sum(nums[:k])  # cur sum window
        maxSum = curSum

        while r < len(nums):
            curSum += nums[r]
            curSum -= nums[l]

            maxSum = max(maxSum, curSum)

            l += 1
            r += 1
        
        return float(maxSum) / k





