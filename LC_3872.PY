class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)

        if n <= 3:
            return n

        diff = []

        for i in range(1, n):
            diff.append(nums[i] - nums[i - 1])

        m = len(diff)

        left = [1] * m
        right = [1] * m

        # Calculate left consecutive differences
        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Calculate right consecutive differences
        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = 2

        # Case 1: Replace an element at the boundary
        for i in range(m):
            ans = max(ans, left[i] + 2)
            ans = max(ans, right[i] + 2)

        # Case 2: Replace a middle element
        for i in range(m - 1):
            total = diff[i] + diff[i + 1]

            if total % 2 == 0:
                d = total // 2

                l = 0
                r = 0

                if i > 0 and diff[i - 1] == d:
                    l = left[i - 1]

                if i + 2 < m and diff[i + 2] == d:
                    r = right[i + 2]

                ans = max(ans, l + 3 + r)

        return min(ans, n)
