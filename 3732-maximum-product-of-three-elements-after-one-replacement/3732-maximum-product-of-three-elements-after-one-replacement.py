class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        n = len(nums)

        max_pair = max(nums[0] * nums[1],
                       nums[n-1] * nums[n-2])

        min_pair = min(nums[0] * nums[1],
                       nums[0] * nums[n-1],
                       nums[n-1] * nums[n-2])

        return max(100000 * max_pair, -100000 * min_pair)