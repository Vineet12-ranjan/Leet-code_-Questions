class Solution(object):
    def toggleLightBulbs(self, bulbs):
        lights = [0] * 101

        for bulb in bulbs:
            lights[bulb] = 1 - lights[bulb]

        ans = []

        for i in range(1, 101):
            if lights[i] == 1:
                ans.append(i)

        return ans
