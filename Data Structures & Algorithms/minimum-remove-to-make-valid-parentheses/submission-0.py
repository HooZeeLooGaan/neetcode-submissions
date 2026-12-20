class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        char_stack = []
        for i, ch in enumerate(s):
            if ch is "(":
                char_stack.append((ch, i))
            elif ch is ")":
                if char_stack and char_stack[-1][0] == '(':
                    char_stack.pop()
                else:
                    char_stack.append((ch, i))
            else:
                continue

        char_stack = char_stack[::-1]
        for char_index in char_stack:
            s = s[:char_index[1]] + s[char_index[1] + 1:]
        return s