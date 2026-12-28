class Solution(object):
    def trailingZeroes(self, n):

        prod = 1

        while n > 1:
            prod = prod * n
            n -= 1

        count = 0
        a = str(prod)

        for i in range(len(a)-1, -1, -1):
            if a[i] == '0':
                count += 1
            else:
                break

        return count