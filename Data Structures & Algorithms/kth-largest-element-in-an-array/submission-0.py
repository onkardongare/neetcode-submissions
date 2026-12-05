import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        lst = []
        heapq.heapify(lst)

        for i in range(len(nums)):

            if len(lst) < k:
                heapq.heappush(lst, nums[i])
            else:
                if lst[0] < nums[i]:
                    heapq.heappop(lst)
                    heapq.heappush(lst, nums[i])
        
        return lst[0]