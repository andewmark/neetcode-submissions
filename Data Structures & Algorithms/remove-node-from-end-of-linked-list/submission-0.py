# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        node = head
        length = 0
        count = 1

        while node:
            length += 1
            node = node.next
        
        remove = length-n
        if remove == 0:
            return head.next

        node = head
        while node:
            if count == remove:
                node.next = node.next.next
                break
            count += 1
            node = node.next

        return head
