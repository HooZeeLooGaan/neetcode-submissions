class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums = sorted(nums)
        min_score = float('inf')
        for right in range(len(nums) - k + 1):
            min_score = min(min_score, nums[right + k - 1] - nums[right])
        return min_score