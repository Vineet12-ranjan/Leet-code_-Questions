
class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for op in operations:
            old = op[0]
            new = op[1]

            index = pos[old]

            nums[index] = new

            del pos[old]
            pos[new] = index

        return nums
