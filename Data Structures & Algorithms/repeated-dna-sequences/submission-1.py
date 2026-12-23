from collections import Counter

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        if len(s) < 10:
            return []

        counter = Counter()
        for i in range(len(s) - 9):
            counter[s[i:i+10]] += 1
        
        return [key for key, value in counter.items() if value > 1]
        
