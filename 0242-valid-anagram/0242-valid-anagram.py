class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        
        sdict = defaultdict(int)
        tdict = defaultdict(int)

        for i in s:
            sdict[i] += 1

        for i in t:
            tdict[i] += 1
        
        return sdict == tdict