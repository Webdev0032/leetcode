class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        max_diff = float('inf')
        res = 0
        for i in range(n-2):
            left = i+1
            right = n-1

            while left<right:
                total = nums[i]+nums[left]+nums[right]
                d = abs(total-target)

                if max_diff > d :
                    max_diff = d
                    res = total
                if res == target:
                    return res
                elif total < target:
                    left+=1
                else:
                    right-=1
        return res
