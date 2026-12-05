class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        cnt = defaultdict()

        for i in range(len(numbers)):

            if numbers[i] in cnt:
                return [cnt[numbers[i]] + 1, i + 1]
            
            cnt[target - numbers[i]] = i
        