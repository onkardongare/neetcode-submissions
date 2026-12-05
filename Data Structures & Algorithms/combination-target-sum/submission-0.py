class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []

        def backtrack(s, subset, i):

            if s == target:
                res.append(subset.copy())
                return

            if s > target or i >= len(nums):
                return
            
            backtrack(s + nums[i], [nums[i]] + subset, i)

            backtrack(s, subset, i+1)

        backtrack(0, [], 0)
        
        return res