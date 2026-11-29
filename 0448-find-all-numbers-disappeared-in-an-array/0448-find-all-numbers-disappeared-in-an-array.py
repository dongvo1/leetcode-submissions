class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        numSet = set(nums)

        res = []

        for i in range(1, len(nums) + 1):   # start at 1 go to len(nums) - +1 bc not inclusive
            if i not in numSet:
                res.append(i)
        return res




        