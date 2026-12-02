from collections import Counter

class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        count_nums = Counter(nums)
        twice = [num for num, freq in count_nums.items() if freq == 2]

        for i in range(len(nums)):
            if (i + 1) not in nums:
                twice.append(i + 1)
                break
        
        return twice
