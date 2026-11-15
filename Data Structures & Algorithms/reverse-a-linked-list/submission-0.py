# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is not None and head.next is not None:
            ans = self.reverseList(head.next)
            temp = ans
            while temp.next is not None:
                temp = temp.next
            temp.next = head
            head.next = None
            return ans
        else:
            return head
