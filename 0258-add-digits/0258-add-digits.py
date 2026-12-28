class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        if num == 0:
            return 0
        while num > 9:
            total = 0
            while num > 0:
                digit = num % 10
                total += digit
                num = num // 10
            num = total
        return num