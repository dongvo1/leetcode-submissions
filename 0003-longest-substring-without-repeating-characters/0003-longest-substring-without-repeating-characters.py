class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        l = 0
        vis = set()
        ans = 0

        for r in range(len(s)):
            while s[r] in vis:
                vis.remove(s[l])
                l += 1
            vis.add(s[r])
            ans = max(ans, r-l+1)
        return ans