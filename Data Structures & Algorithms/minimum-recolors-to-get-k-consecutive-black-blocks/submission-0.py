from collections import Counter

class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        counter_map = Counter(blocks[:k])
        if len(blocks) <= k:
            return counter_map['W']
        min_steps = float("inf")
        for right in range(k, len(blocks)):
            counter_map[blocks[right - k]] -= 1
            counter_map[blocks[right]] += 1
            min_steps = min(min_steps, counter_map['W'])
        return min_steps