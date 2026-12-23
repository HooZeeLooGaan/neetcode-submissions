class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []

        reference = sorted(p)
        indices = []

        for i in range(len(s) - len(p) + 1):
            if reference == sorted(s[i:len(p)+i]):
                indices.append(i)
        return indices