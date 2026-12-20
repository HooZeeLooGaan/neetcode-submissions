class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        right = left = -1
        max_seen = nums[0]
        for i in range(1, len(nums)):
            if nums[i] < max_seen:
                right = i
            else:
                max_seen = nums[i]

        if right == -1:
            return 0

        min_seen = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] > min_seen:
                left = i
            else:
                min_seen = nums[i]

        return right - left + 1 

        
        
        stack = []
        in_subarray = False
        for i in range(1, len(nums)):
            if in_subarray and nums[i] < nums[i - 1]:
                return len(stack) + 1

            if nums[i] < nums[i - 1]:
                in_subarray = not in_subarray
                stack.append(nums[i - 1])
            
            if in_subarray:
                stack.append(nums[i])
        return len(stack)