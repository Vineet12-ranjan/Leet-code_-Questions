
class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        P = [0] * (n + 1)
        Q = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            Q[i + 1] = Q[i] + cost[i]

        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = []

            def add(m, b):
                while len(hull) >= 2:
                    m1, b1 = hull[-2]
                    m2, b2 = hull[-1]

                    if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                        hull.pop()
                    else:
                        break

                hull.append((m, b))

            def query(x):
                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        hull.pop(0)
                    else:
                        break

                m, b = hull[0]
                return m * x + b

            for i in range(t, n + 1):
                j = i - 1

                if prev[j] != INF:
                    add(-Q[j], prev[j])

                x = P[i] + k * t

                if hull:
                    curr[i] = x * Q[i] + query(x)

            ans = min(ans, curr[n])
            prev = curr

        return ans
