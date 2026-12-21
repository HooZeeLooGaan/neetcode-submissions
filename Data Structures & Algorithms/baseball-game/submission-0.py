class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for operation in operations:
            match(operation):
                case '+':
                    left = stack[-1]
                    right = stack[-2]
                    stack.append(left + right)
                case 'C':
                    stack.pop()
                case 'D':
                    top = stack[-1]
                    stack.append(top * 2)
                case _:
                    stack.append(int(operation))
        return sum(stack)