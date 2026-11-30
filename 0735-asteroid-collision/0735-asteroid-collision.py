class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        
        # find left ast
        # abs ()
        stack = []

        for i in asteroids:
            if i > 0:
                stack.append(i)
            else:
                while stack and stack[-1] > 0 and stack[-1] < -i:
                    stack.pop()
                if stack and stack[-1] == -i:
                    stack.pop()
                    continue
                if not stack or stack[-1] < 0:
                    stack.append(i)
        return stack