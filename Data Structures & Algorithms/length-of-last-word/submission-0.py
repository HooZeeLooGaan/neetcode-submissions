class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        count = 0
        for c in s.strip()[::-1]:
            if c == ' ':
                return count
            count += 1

        return count

        