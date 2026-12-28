class Solution(object):
    def isPerfectSquare(self, num):
        """
        :type num: int
        :rtype: bool
        """
        if num <= 0:
            return False
        start = 1
        end = num
        while start <= end:
            mid = (start + end) //2
            square = mid * mid
            if square == num:
                return True
            elif square < num:
                start = mid+1
            else:
                end = mid-1
        return False