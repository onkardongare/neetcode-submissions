# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast = head, head.next
        cnt = 1
        while fast and fast.next:
            cnt += 1
            slow = slow.next
            fast = fast.next.next

        if fast:
            cnt = (cnt * 2) - n
        else:
            cnt = ((cnt * 2) - 1) - n
        
        if cnt == 0:
            return head.next
        
        if n == 1:
            while slow.next.next:
                slow = slow.next
            slow.next = None
            return head
        
        temp = head
        for i in range(1, cnt):
            temp = temp.next
        temp.next = temp.next.next
        return head

        
        
