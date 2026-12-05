import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        lst = []
        heapq.heapify(lst)

        for i in range(len(points)):

            dist = ((points[i][0])**2 + (points[i][1])**2) ** 0.5

            if len(lst) < k:
                heapq.heappush(lst, [-dist, i])
            else:
                if abs(lst[0][0]) > dist:
                    heapq.heappop(lst)
                    heapq.heappush(lst, [-dist, i])
        res = []
        for i in range(len(lst)):
            res.append(points[lst[i][1]])
            
        return res

            
