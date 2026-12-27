class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        temp = num
        count = 0
        while num > 0:
            digit = num % 10
            if temp % digit == 0:
                count += 1
            num = num // 10
        return count

        