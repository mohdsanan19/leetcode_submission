# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        start = 1
        end = n+1
        while start <= end:
            mid = (start + end) // 2
            if isBadVersion(mid):
                ans = mid
                end = mid-1
            else:
                start = mid+1
        return ans

        