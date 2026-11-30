class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        
        # example test case 1
        # nums = [8,9,10,2,4,6]
        # target = 4

        # l = 0
        # r = 5
        # m = 2

        # l = 3
        # r = 5
        # m = 4

        l, r = 0 , len(nums)-1
        while l < r:
            mid = (l+r)//2
            if nums[mid] <= nums[-1]:
                r = mid
            else:
                l = mid+1
        # l represents the lowest element
        if target > nums[-1]:
            r = l-1
            l = 0
        else:
            r = len(nums)-1
        
        while l < r:
            mid = (l+r)//2
            if nums[mid] >= target:
                r = mid
            else:
                l = mid+1
        return l if nums[l] == target else -1
    
