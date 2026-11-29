class Solution:
    def reverse(self, x):
        if x < 0:
            sign = -1
        else:
            sign = 1

        x = abs(x)
        rev = 0

        while x > 0:
            digit = x % 10
            x //= 10

            if rev > (2**31 - 1 - digit) // 10:
                if sign == 1 or rev > 214748364:
                    return 0
                if sign == -1 and rev == 214748364 and digit > 8:
                    return 0

            rev = rev * 10 + digit

        rev = rev * sign
        return rev