from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        num_count = Counter(nums)

        return [num for num, frequency in num_count.items() if frequency > len(nums)//3]