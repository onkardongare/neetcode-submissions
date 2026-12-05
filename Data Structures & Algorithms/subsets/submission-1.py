class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i, subset):
            if i == len(nums):
                res.append(subset.copy())
                return
            
            # include ith element
            backtrack(i + 1, subset + [nums[i]])

            # exclude ith element
            backtrack(i + 1, subset)
        
        backtrack(0, [])
        return res

