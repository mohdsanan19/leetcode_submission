class Solution(object):
    def getRow(self, rowIndex):
        """
        :type rowIndex: int
        :rtype: List[int]
        """

        ans = []
        if rowIndex == 0:
            return [1]
        if rowIndex == 1:
            return [1,1]
        for i in range(rowIndex+1):
            res = []
            temp = []

            for j in range(i+1):
                if i == rowIndex:
                    if j== 0 or j == rowIndex:
                        temp.append(1)
                    else:
                        temp.append(ans[i-1][j-1] + ans[i-1][j])

                if j == 0 or j == i:
                    res.append(1)
                else: 
                    res.append(ans[i-1][j-1] + ans[i-1][j])
            ans.append(res)
        return temp
        
        
            