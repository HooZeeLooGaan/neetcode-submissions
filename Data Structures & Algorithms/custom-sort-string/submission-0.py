from collections import Counter

class Solution:
    def customSortString(self, order: str, s: str) -> str:
        char_freq = Counter(s)
        res = ""
        for c in order:
            res += c * char_freq[c]
            if c in char_freq:
                char_freq.pop(c)

        for item in char_freq.items():
            res += item[0] * item[1]
        return res
