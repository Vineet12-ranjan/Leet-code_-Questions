class Solution(object):
    def appealSum(self, s):
        last = {}
        curr = 0
        ans = 0

        for i in range(len(s)):
            prev = last.get(s[i], -1)

            curr += i - prev
            ans += curr

            last[s[i]] = i

        return ans
