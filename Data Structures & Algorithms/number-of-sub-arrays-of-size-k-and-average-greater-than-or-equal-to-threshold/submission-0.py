class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        count = 0
        for left in range(len(arr) - k + 1):
            if sum(arr[left : left + k])/k >= threshold:
                count += 1

        return count
