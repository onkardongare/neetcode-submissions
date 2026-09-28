# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = sorted = None

        while list1 and list2:
            if list1.val < list2.val:
                if sorted is None:
                    head = sorted = list1
                else:
                    tmp = list1
                    sorted.next = tmp
                    sorted = tmp
                list1 = list1.next
            else:
                if sorted is None:
                    head = sorted = list2
                else:
                    tmp = list2
                    sorted.next = tmp
                    sorted = tmp
                list2 = list2.next

        while list1:
                if sorted is None:
                   head = sorted = list1
                else:
                    tmp = list1
                    sorted.next = tmp
                    sorted = tmp
                list1 = list1.next
        
        while list2:
                if sorted is None:
                   head = sorted = list2
                else:
                    tmp = list2
                    sorted.next = tmp
                    sorted = tmp
                list2 = list2.next
        return head

        