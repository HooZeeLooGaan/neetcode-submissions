class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        stack = []
        push_ptr = pop_ptr = 0
        for pushed_element in pushed:
            stack.append(pushed_element)
            while stack and pop_ptr < len(popped) and stack[-1] == popped[pop_ptr]:
                stack.pop()
                pop_ptr += 1
        return not stack
        # while push_ptr < len(pushed) or pop_ptr < len(popped):
        #     if stack and popped[pop_ptr] == stack[-1]:
        #         stack.pop()
        #         pop_ptr += 1
        #     else:
        #         stack.append(pushed[push_ptr])
        #         push_ptr += 1
        #     print(stack)

        # # return True if not stack else False

