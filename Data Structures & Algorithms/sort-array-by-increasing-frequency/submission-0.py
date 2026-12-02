from collections import Counter
class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        frequency_dict = dict(sorted(Counter(nums).items(), key=lambda item: item[1]))
        repeating_freq = 0
        repeating_items = []
        res = []

        for frequency in frequency_dict.items():
            if repeating_freq == frequency[1]:
                repeating_items.extend([frequency[0]] * frequency[1])
            else:
                if repeating_items:
                    res.extend(sorted(repeating_items, reverse=True))
                repeating_freq = frequency[1]
                repeating_items = ([frequency[0]] * frequency[1])
                
        if repeating_items:
            res.extend(sorted(repeating_items, reverse=True))

        return res
