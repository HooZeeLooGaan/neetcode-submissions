from collections import Counter
class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        count = Counter()
        for word in words:
            count += Counter(word)
        
        freq = set(count.values())
        for f in freq:
            if f % len(words) != 0:
                return False

        return True