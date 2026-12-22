class Solution(object):
    def minDeletion(self, s, k):
        from collections import Counter

        freq = list(Counter(s).values())

        if len(freq) <= k:
            return 0

        freq.sort()

        return sum(freq[:len(freq) - k])
