class Solution(object):
    def singleNumber(self, nums):
        hash_set = set()
        for i in nums:
            if i in hash_set:
                hash_set.remove(i)
                continue
            hash_set.add(i)
        return list(hash_set)[0]



        # res = 0
        # for i in nums:
        #     res ^= i 
        # return res


        
        # hash_map = {}

        # for i in nums:
        #     hash_map[i] = hash_map.get(i,0)+1

        # for i in list(hash_map.keys()):
        #     if hash_map[i] == 1:
        #         return i 
        