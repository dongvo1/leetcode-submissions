class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        pref = defaultdict(int)
        running = 0
        ans = 0
        pref[0] = 1

        for i in range(len(nums)):
            running += nums[i]
            ans += pref[running-k]
            pref[running] += 1
            
        return ans