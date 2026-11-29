class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        
        tdict = defaultdict(int)

        for i in range(len(nums)):
            if target - nums[i] in tdict:
                return [tdict[target - nums[i]], i]
            tdict[nums[i]] = i
        return []