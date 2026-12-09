class Solution(object):
    def threeSum(self, nums):
       nums.sort()
       res = []
       for k in range(len(nums)-2):
            if k>0 and nums[k] == nums[k-1]:
                continue
            i = k+1 
            j = len(nums)-1 
            while i<j:
                t = nums[k] + nums[i] + nums[j]
                if t == 0:
                    res.append([nums[k], nums[i], nums[j]])
                    i+=1 
                elif t <0:
                    i+=1
                else:   
                    j-=1 
                    continue
                while i<j and nums[i] == nums[i-1]:
                    i+=1
       return res