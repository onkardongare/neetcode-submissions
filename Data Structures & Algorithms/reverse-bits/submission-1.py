class Solution:
    def reverseBits(self, n: int) -> int:
        num = ""
        res = 0
        while n > 0:
            if n % 2 == 0:
                num = '0' + num
            else:
                num = '1' + num
            n = n // 2

        print(num)

        for i in range(len(num)):
            res += (2 ** (31-i)) * int(num[-i-1])

        return res
