# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        tail1 = list1
        tail2 = list2
        combinedList = ListNode(0)
        tailCombined = combinedList

        while tail1 != None and tail2 != None:
            if tail1.val < tail2.val:
                tailCombined.next = tail1
                tailCombined = tail1
                tail1 = tail1.next
            else:
                tailCombined.next = tail2
                tailCombined = tail2
                tail2 = tail2.next

        if tail1 == None and tail2 != None:
            tailCombined.next = tail2
        else:
            tailCombined.next = tail1
        
        return combinedList.next

