class Solution(object):
    def titleToNumber(self, col):
        """
        :type columnTitle: str
        :rtype: int
        """
        ans = 0
        for i in range(len(col)):
            val = ord(col[i]) - ord('A') +1
            ans = ans * 26 + val
        return ans