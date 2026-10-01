class Solution:
    def hammingWeight(self, n: int) -> int:
        cnt = 0
        while n:
            n = n & (n-1)
            cnt += 1
        return cnt
        
        # while n:
        #     cnt += 1 if n & 1 else 0
        #     n >>= 1  # n = n >> 1
        # return cnt