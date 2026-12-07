class Solution(object):
    def plusOne(self, nums):
        for i in range(len(nums)-1 , -1 , -1):
            if nums[i] != 9: 
                nums[i] += 1
                return nums
            nums[i] = 0
        return [1] + nums
        