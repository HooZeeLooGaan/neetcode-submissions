# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        half = full = head

        while full and full.next:
            half = half.next
            full = full.next.next
        
        prev = half
        half = half.next
        prev.next = None
        while half:
            nxt = half.next
            half.next = prev
            prev = half
            half = nxt

        twin = prev
        max_sum = 0
        while twin:
            max_sum = max(max_sum, twin.val + head.val)
            twin = twin.next
            head = head.next

        return max_sum