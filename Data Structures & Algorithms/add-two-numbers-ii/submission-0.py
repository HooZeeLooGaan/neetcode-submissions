# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def _reverseList(self, curr: ListNode) -> ListNode:
        prev = curr
        curr = curr.next
        prev.next = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not l1: return l2
        if not l2: return l1

        l1_reverse = self._reverseList(l1)
        l2_reverse = self._reverseList(l2)

        l3_reverse = l3 = ListNode(0)
        carry = 0
        while l1_reverse and l2_reverse:
            summ = l1_reverse.val + l2_reverse.val + carry
            l3_reverse.next = ListNode(summ % 10)
            carry = summ // 10

            l1_reverse = l1_reverse.next
            l2_reverse = l2_reverse.next
            l3_reverse = l3_reverse.next 

        while l1_reverse:
            summ = l1_reverse.val + carry
            l3_reverse.next = ListNode(summ % 10)
            carry = summ // 10
            
            l1_reverse = l1_reverse.next
            l3_reverse = l3_reverse.next 
        
        while l2_reverse:
            summ = l2_reverse.val + carry
            l3_reverse.next = ListNode(summ % 10)
            carry = summ // 10
            
            l2_reverse = l2_reverse.next
            l3_reverse = l3_reverse.next 

        if carry:
            l3_reverse.next = ListNode(carry)

        temp = l3
        l3 = l3.next
        temp.next = None

        return self._reverseList(l3)