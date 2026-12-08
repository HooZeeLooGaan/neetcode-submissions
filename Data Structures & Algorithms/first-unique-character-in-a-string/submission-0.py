from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count_map = Counter(s)
        for i, char in enumerate(s):
            if count_map[char] == 1:
                return i

        return -1