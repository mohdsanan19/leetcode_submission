class Solution(object):
    def convertToTitle(self, col):
        temp = ""

        while col > 0:
            col -= 1
            rem = col % 26

            ch = chr(ord('A') + rem)
            temp += ch

            col = col // 26

        return temp[::-1]