class Solution(object):
    def maxProfit(self, n, edges, score):
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue

            pos = bin(mask).count('1') + 1

            for i in range(n):
                if mask & (1 << i):
                    continue

                if (mask & pre[i]) == pre[i]:
                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[(1 << n) - 1]
