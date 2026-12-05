"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head
        
        d = {}
        temp = head
        while temp:
            d[temp] = Node(temp.val)
            temp = temp.next

        temp = head
        while temp:
            d[temp].next = d[temp.next] if temp.next else None
            d[temp].random = d[temp.random] if temp.random else None
            temp = temp.next
        
        return d[head]
