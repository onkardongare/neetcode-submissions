class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return 1

        srt = sorted(nums)
        max = 0
        cmax = 1

        for i in range(1, len(srt)):
            
            if srt[i] - 1 == srt[i-1] or srt[i] == srt[i-1]:
                if not (srt[i] == srt[i-1]):
                    cmax += 1  
            else:
                if max < cmax:
                    max = cmax
                cmax = 1
            if max < cmax:
                max = cmax


        return max