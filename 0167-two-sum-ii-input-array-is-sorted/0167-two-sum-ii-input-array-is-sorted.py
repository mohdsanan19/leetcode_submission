class Solution(object):
    def twoSum(self, n, t):
       
        i = 0
        j = len(n) - 1
        while 6:
            tem = n[i] + n[j]
            if tem == t:   return [i+1 , j+1]
            if tem < t:   i+=1 
            else: j-=1
        