class Solution(object):
    def transpose(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        ans = []
        row = len(matrix)
        col = len(matrix[0])
        for i in range(col):
            res =[]
            for j in range(row):
                res.append(matrix[j][i])
            ans.append(res)
                
        return ans 