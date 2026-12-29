class Solution(object):
    def addStrings(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        ans = ""
        i = len(num1)-1
        j = len(num2)-1
        carry = 0
        while i >= 0 and j >= 0:
            ch = int(num1[i])+ int(num2[j]) + carry 
        
            digit = ch % 10
            carry = ch // 10
            ans+=str(digit)
            i -= 1
            j -= 1
        while i>=0:
            ch = int(num1[i]) + carry
            digit = ch % 10
            ans+= str(digit)
            carry = ch//10
            i -= 1
        while j>=0:
            ch = int(num2[j]) + carry
            digit = ch % 10
            ans+=str(digit)
            carry = ch//10
            j -= 1
        if carry > 0:
            ans+=str(carry)
        
        return ans[::-1]

