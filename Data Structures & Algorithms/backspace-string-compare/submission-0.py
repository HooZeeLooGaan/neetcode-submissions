class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s_stack = []
        t_stack = []
        for i in range(max(len(s), len(t))):
            if i < len(s):
                if s[i] == "#":
                    if len(s_stack) > 0:
                        s_stack.pop()
                else:
                    s_stack.append(s[i])

            if i < len(t):
                if t[i] == "#":
                    if len(t_stack) > 0:
                        t_stack.pop()
                else:
                    t_stack.append(t[i])
            
        return s_stack == t_stack
