# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # loop through the list if head.next != i + 1
        seen = set()
        while head != None:
            if id(head) in seen:
                return True
            seen.add(id(head))
            head = head.next

        return False