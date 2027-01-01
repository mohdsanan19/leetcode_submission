class Solution(object):
    def diagonalSum(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: int
        """
        ans  = 0
        n = len(mat)
        for i in range(n):
            for j in range(n):
                if i == j:
                    ans+=(mat[i][j])
                elif j == n-i-1:
                    ans+=mat[i][j]
        return ans
