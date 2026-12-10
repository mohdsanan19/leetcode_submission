class Solution(object):
    def singleNumber(self, nums):
        res = 0
        for i in nums:
            res ^= i 
        return res


        
        # hash_map = {}

        # for i in nums:
        #     hash_map[i] = hash_map.get(i,0)+1

        # for i in list(hash_map.keys()):
        #     if hash_map[i] == 1:
        #         return i 
        