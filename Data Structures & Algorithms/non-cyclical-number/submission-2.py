class Solution:
    def isHappy(self, n: int) -> bool:
        def callme(n, visited):
            if n == 1:
                return True
            sadd = 0
            for i in str(n):
                sadd += (int(i)) ** 2

            if sadd in visited:
                return False

            visited.add(sadd)
            return callme(sadd, visited)
        return callme(n, set())