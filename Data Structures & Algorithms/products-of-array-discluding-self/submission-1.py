class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        multi = 1
        for i in nums:
            if i == 0:
                zero_count += 1
            else:
                multi *= i
        
        res = [0] * len(nums)
        j = 0
        print("zero count", zero_count)
        print("mulit",multi)

        if zero_count >= 1:
            if zero_count == 1:
                for i in range(len(nums)):
                    if nums[i] == 0:
                        res[i] = multi
                        return res
            return res

        for n in nums:  
            if abs(n) > n :
                res[j] = int(multi / n)
            else:
                res[j] = int(multi / n)
            j += 1

        return res

                