# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy=ListNode(0,head)
        prev=dummy
        while prev.next and prev.next.next:
            first=prev.next
            second=prev.next.next
            third=second.next
            prev.next=second
            second.next=first
            first.next=third
            prev=first
        return dummy.next