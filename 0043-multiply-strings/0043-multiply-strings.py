class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        ans = "" 
        if num1 == "0" or num2 == "0":
            return "0"
        count = 0
        for i in range(len(num2)-1,-1,-1):
            temp = ""
            carry = 0
            for j in range(len(num1)-1,-1,-1):
                ch = int(num2[i]) * int(num1[j]) + carry
                
                digit  = ch % 10
                temp += str(digit)
                carry = ch // 10
                
            if carry:
                temp += str(carry)
            temp = temp[::-1]
            temp += "0" * count
            count += 1

            x = len(ans)-1
            y = len(temp)-1

            res = ""
            carry = 0
            while x>=0 or y >= 0 or carry:
                a = int(ans[x]) if x >= 0 else 0
                b = int(temp[y]) if y >=0 else 0
                
                c = a + b + carry
                res += str(c % 10)
                carry = c // 10

                x -= 1
                y -= 1
            ans = res[::-1]
        return ans
                



