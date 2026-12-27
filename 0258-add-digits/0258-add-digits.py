class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        total = 0
        while num >= 10:
            total = 0

            while num > 0:
                digit = num % 10
                total += digit
                num = num // 10

            num = total

        return num

