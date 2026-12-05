import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones) == 1:
            return stones[0]

        for i in range(len(stones)):
            stones[i] = - stones[i]

        heapq.heapify(stones)

        while len(stones) > 1:

            a = heapq.heappop(stones)
            b = heapq.heappop(stones)

            res = abs(b-a)

            heapq.heappush(stones, -res)
        
        return -stones[0]

