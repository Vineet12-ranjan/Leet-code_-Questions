class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0,i - lights[i])
                right = min(n - 1, i + lights[i])
                diff[left] += 1
                diff[right + 1] -=1

        count = 0
        active = 0
        i = 0
        while i < n:
            active += diff[i]

            if active > 0:
                i += 1

            else:
                count += 1
                i += 3

                for j in range(i - 2, min(i,n)):
                    active += diff[j]
                

        return count
        
