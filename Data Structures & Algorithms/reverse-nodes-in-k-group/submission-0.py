# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        prevGroup = dummy
        groupEnd = prevGroup
        
        while True:
            for i in range(k):
                if groupEnd.next:
                    groupEnd = groupEnd.next
                else:
                    return dummy.next
            
            nextGroup = groupEnd.next
            prev = nextGroup
            curr = prevGroup.next
            
            for i in range(k):
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            
            temp = prevGroup.next
            prevGroup.next = prev
            prevGroup = temp
            groupEnd = prevGroup

            
