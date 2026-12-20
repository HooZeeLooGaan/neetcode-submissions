# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True

        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        reverse = slow
        reverse_minus_one = None
        while reverse:
            reverse_next = reverse.next
            reverse.next = reverse_minus_one
            reverse_minus_one = reverse
            reverse = reverse_next

        tail = reverse_minus_one
        while tail:
            if tail.val != head.val:
                return False
            tail = tail.next
            head = head.next

        return True
        

