# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if not head:
            return
        curr=head
        size=0
        while curr.next:
            curr=curr.next
            size+=1
        size+=1
        tail=curr
        if size==0 or (k%size)==0:
            return head
        for i in range(k%size):
            tail.next=head
            curr=head
            while curr.next:
                if curr.next==tail:
                    curr.next=None
                    head=tail
                    tail=curr
                    break
                else:
                    curr=curr.next
        return head