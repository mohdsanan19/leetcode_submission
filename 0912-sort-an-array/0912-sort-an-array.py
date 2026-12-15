class Solution(object):
    def sortArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
        def merg(nums,start,mid,end):
            res = []
            i=start
            j=mid+1
            while i<=mid and j<=end:
                if nums[i] <= nums[j]:
                    res.append(nums[i])
                    i+=1
                else:
                    res.append(nums[j])
                    j+=1

            while(i<=mid):
                res.append(nums[i])
                i+=1
            while(j<=end):
                res.append(nums[j])
                j+=1

            for k in range(len(res)):
                nums[start+k] = res[k]

        def mergSort(nums,start,end):
            if start >= end:
                return 
            mid = (start + end)//2
            mergSort(nums,start,mid)
            mergSort(nums,mid+1,end)
            merg(nums,start,mid,end)
        

        mergSort(nums,0,len(nums)-1)
        return nums
            