class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        
                
        vis = set()

        for i in nums:
            if i in vis:
                return True
            vis.add(i)
        return False