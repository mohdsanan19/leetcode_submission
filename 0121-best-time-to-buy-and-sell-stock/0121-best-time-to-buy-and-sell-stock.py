class Solution(object):
    def maxProfit(self, p):
        
        profit = 0 
        i = 0
        for j in range(1,len(p)):
            if p[i] < p[j]:
                profit = max(profit , p[j]- p[i])
            else: i = j
        return profit
        