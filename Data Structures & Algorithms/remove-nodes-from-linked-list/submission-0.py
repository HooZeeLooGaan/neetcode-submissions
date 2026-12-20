# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        left = right = head
        stack = []
        while left:
            while stack and stack[-1].val < left.val:
                stack.pop()
            stack.append(left)
            left = left.next

        head = curr = stack[0]
        for i in range(1, len(stack)):
            curr.next = stack[i]
            curr = stack[i]
        curr.next = None
        return head
            