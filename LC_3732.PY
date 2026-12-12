
class Solution(object):
    def maxProduct(self, nums):
        nums.sort()

        n = len(nums)

        # Maximum product of two elements
        arr = sorted(nums, key=abs, reverse=True)

        pair = abs(arr[0] * arr[1])

        # Replace exactly one element
        replaced = pair * 100000

        # If n >= 4, we can preserve any original triple
        if n >= 4:
            original = max(
                nums[n-1] * nums[n-2] * nums[n-3],
                nums[0] * nums[1] * nums[n-1]
            )
            return max(original, replaced)

        return replaced
