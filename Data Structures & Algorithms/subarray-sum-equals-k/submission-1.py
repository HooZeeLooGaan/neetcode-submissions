from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        num_dict = defaultdict(int)
        num_dict[0] = 1

        curr_sum = 0
        ans = 0
        for num in nums:
            curr_sum += num
            ans += num_dict[curr_sum - k]
            num_dict[curr_sum] += 1

        return ans



        nos = 0
        for i in range(len(nums)):
            prefix_sum = nums[i]
            if prefix_sum == k:
                nos += 1

            for j in range(i + 1, len(nums)):
                prefix_sum += nums[j]
                if prefix_sum == k:
                    nos += 1

        return nos