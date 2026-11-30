class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        reals = ""
        for i in s:
            if i.isalnum():
                reals += i.lower()

        l, r = 0, len(reals) - 1

        for i in range(len(reals)):
            if reals[l] != reals[r]:
                return False
            l += 1
            r -= 1
        return True

        