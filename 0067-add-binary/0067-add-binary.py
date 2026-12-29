class Solution(object):
    def addBinary(self, a, b):
        """
        :type a: str
        :type b: str
        :rtype: str
        """
        ans = ""
        i = len(a)-1
        j = len(b)-1
        carry = 0
        while i>=0 and j>=0:
            if a[i] == "0"  and b[j] == "0" and carry == 0:
                ans += "0"
            else: 
                ch = int(a[i]) + int(b[j]) + carry
                if ch == 3:
                    ans += "1"
                    carry = 1
                elif ch == 2:
                    ans += "0"
                    carry = 1
                else :
                    carry = 0
                    ans += "1"
            i -=1
            j -=1
        while i>= 0:
            ch = int(a[i]) + carry

            if ch == 2:
                ans += "0"
                carry = 1
            else:
                ans += str(ch)
                carry = 0

            i -= 1
        while j>= 0:
            ch = int(b[j]) + carry

            if ch == 2:
                ans += "0"
                carry = 1
            else:
                ans += str(ch)
                carry = 0

            j -= 1
        if carry >0:
            ans += str(carry)
        return ans[::-1]
        