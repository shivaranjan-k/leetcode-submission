# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:

        def gcd(a,b):
            while b > 0:
                a,b = b,a%b
            return a

        curr = head
        while curr and curr.next:
            n1 = curr.val
            n2 = curr.next.val

            new_node = ListNode(gcd(n1,n2),curr.next)

            curr.next = new_node

            curr = new_node.next
            

        return head

        


