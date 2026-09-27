class Solution:
    def maxArea(self, heights: List[int]) -> int:
        sol = 0
        lmax = 0
        rmax = len(heights)-1
        
        while lmax < rmax:
            maxh = min(heights[lmax], heights[rmax])
            calc = maxh * (rmax-lmax)

            if calc > sol:
                sol = calc
            
            if heights[lmax] > heights[rmax]:
                rmax -= 1
            else:
                lmax += 1
        return sol


