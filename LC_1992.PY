
class Solution(object):
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    # Check if this is the top-left corner
                    if (i > 0 and land[i-1][j] == 1) or (j > 0 and land[i][j-1] == 1):
                        continue

                    r = i
                    c = j

                    # Find bottom row
                    while r + 1 < m and land[r+1][j] == 1:
                        r += 1

                    # Find right column
                    while c + 1 < n and land[i][c+1] == 1:
                        c += 1

                    ans.append([i, j, r, c])

        return ans
