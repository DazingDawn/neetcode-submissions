# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        combined_list = ListNode(0)
        tail_combined = combined_list
        tail1 = list1
        tail2 = list2

        while tail1 != None and tail2 != None:
            if tail1.val < tail2.val:
                tail_combined.next = ListNode(tail1.val)
                tail_combined = tail_combined.next
                tail1 = tail1.next
            else:
                tail_combined.next = ListNode(tail2.val)
                tail_combined = tail_combined.next
                tail2 = tail2.next

        if tail1 == None and tail2 != None:
            tail_combined.next = tail2

        if tail2 == None and tail1 != None:
            tail_combined.next = tail1

        return combined_list.next

