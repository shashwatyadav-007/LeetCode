class Solution:
    def addStrings(self, num1: str, num2: str) -> str:

        i = len(num1) - 1
        j = len(num2) - 1

        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry:

            a = 0
            b = 0

            if i >= 0:
                a = ord(num1[i]) - ord('0')

            if j >= 0:
                b = ord(num2[j]) - ord('0')

            total = a + b + carry

            carry = total // 10
            digit = total % 10

            result.append(str(digit))

            i -= 1
            j -= 1

        return ''.join(result[::-1])