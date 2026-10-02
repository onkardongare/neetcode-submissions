class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        dp = [0] * (len(cost))
        dp[0] = cost[0]
        dp[1] = cost[1]

        for i in range(2, len(cost)):
            dp[i] = cost[i] + (dp[i-1] if dp[i-1] <= dp[i-2] else dp[i-2])

        return dp[-1] if dp[-1] < dp[-2] else dp[-2]