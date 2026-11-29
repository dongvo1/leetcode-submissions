class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """

        adict = defaultdict(list)

        for i in strs:
            temp = str(sorted(list(i)))
            adict[temp].append(i)

        return list(adict.values())
        