class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        #   -> 2 ->
        # 0 -> 1 -> 3

        # 0  1  2  3 

        # 1  3  3
        # 2

        adj = [[] for i in range(numCourses)]
        ins = [0] * numCourses

        for u, v in prerequisites:
            adj[v].append(u)
            ins[u]+= 1
        
        q = deque()
        ans = []
        for i in range(numCourses):
            if ins[i] == 0:
                q.append(i)
                ans.append(i)
        
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                for nei in adj[node]:
                    ins[nei] -= 1
                    if ins[nei] == 0:
                        q.append(nei)
                        ans.append(nei)
        return ans if len(ans) == numCourses else []

        

