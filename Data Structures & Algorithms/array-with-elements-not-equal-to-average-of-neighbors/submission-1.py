class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        nums.sort()
        res = [0] * len(nums)
        
        left = i = 0 
        right = len(nums) // 2

        while i < len(nums):
            if i % 2 == 0:
                res[i] = nums[right]
                right += 1
            else:
                res[i] = nums[left]
                left += 1

            i += 1

        return res
