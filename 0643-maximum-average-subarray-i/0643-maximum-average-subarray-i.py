class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        
        l = 0
        curSum = sum(nums[:k])
        maxSum = curSum

        for r in range(k, len(nums)):
            curSum += nums[r]
            curSum -= nums[l]

            maxSum = max(curSum, maxSum)

            l += 1
        return float(maxSum) / k




