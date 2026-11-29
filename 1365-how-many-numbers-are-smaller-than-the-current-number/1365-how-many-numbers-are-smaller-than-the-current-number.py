class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        # sort
        # dict key -> number, value -> index - if 8 is at index 4 there should be 4 smaller number than 8

        sdict = {}
        sortedNum = sorted(nums)

        for i in range(len(sortedNum)):
            if sortedNum[i] not in sdict:
                sdict[sortedNum[i]] = i
        
        ans = []
        for i in nums:
            ans.append(sdict[i])

        return ans
        