from collections import Counter

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k < 1: return False
        k += 1
        nums_count = Counter(nums[:k])
        if [value for _, value in nums_count.items() if value > 1]:
            return True
        for i in range(k, len(nums)):
            nums_count[nums[i - k]] -= 1
            nums_count[nums[i]] += 1
            
            if [value for _, value in nums_count.items() if value > 1]:
                return True

        return False
