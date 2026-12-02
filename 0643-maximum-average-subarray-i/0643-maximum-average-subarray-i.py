class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        
        curSum = sum(nums[:k])
        l = 0
        maxSum = curSum

        for r in range(k, len(nums)):
            curSum += nums[r]
            curSum -= nums[l]
            maxSum = max(curSum, maxSum)

            l += 1

        return  float(maxSum) / k

            
