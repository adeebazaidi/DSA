# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def insertGreatestCommonDivisors(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr = head

        while curr and curr.next:
            a = curr.val
            b = curr.next.val

            gcd = self.findGCD(a, b)

            newNode = ListNode(gcd)

            newNode.next = curr.next
            curr.next = newNode

            curr = newNode.next

        return head

    def findGCD(self, a, b):
        while b:
            a, b = b, a % b

        return a
