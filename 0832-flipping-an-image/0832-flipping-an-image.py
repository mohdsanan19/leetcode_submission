class Solution(object):
    def flipAndInvertImage(self, image):
        """
        :type image: List[List[int]]
        :rtype: List[List[int]]
        """
        n = len(image)
        m = len(image)
        ans = []
        for i in range(n):
            res = []
            for j in range(m-1,-1,-1):
                res.append(image[i][j])
            ans.append(res)
        for i in range(n):
            for j in range(m):
                if ans[i][j] == 1:
                    ans[i][j] = 0
                else:
                    ans[i][j] =1
            

        return ans

