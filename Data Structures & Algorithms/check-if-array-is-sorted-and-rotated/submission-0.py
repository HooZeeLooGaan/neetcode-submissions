class Solution:
    def check(self, nums: List[int]) -> bool:
        drop = False

        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                if drop:
                    return False
                drop = True
        if drop and nums[-1] > nums[0]:
            return False
        return True
            