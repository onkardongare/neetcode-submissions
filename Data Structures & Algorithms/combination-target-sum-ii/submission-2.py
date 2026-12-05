class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()
        res = []

        def backtrack(i, subset, s):

            if s == target:
                res.append(subset.copy())
                return

            if i > len(candidates):
                return

            for j in range(i, len(candidates)):

                if j > i and candidates[j] == candidates[j-1]:
                    continue

                if s + candidates[j] > target:
                    break

                subset.append(candidates[j])
                backtrack(j+1, subset, s + candidates[j])
                subset.pop()

        backtrack(0, [], 0)
        return res
