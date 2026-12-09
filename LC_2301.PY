
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        graph = {}

        for old, new in mappings:
            if old not in graph:
                graph[old] = set()
            graph[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                a = sub[j]
                b = s[i + j]

                if a != b and b not in graph.get(a, set()):
                    match = False
                    break

            if match:
                return True

        return False
