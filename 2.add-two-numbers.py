#
# @lc app=leetcode.cn id=2 lang=python
# @lcpr version=30204
#
# [2] 两数相加
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 节点最终返回 l1
class Solution(object):
    def addTwoNumbers(self, l1, l2,carry=0):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curl1 = l1
        curl2 = l2
        curl = dummy = ListNode()
        sum = 0
        while True:
            carry = sum
            if curl1 and curl2 and carry:
                break 
            if curl1:
                carry += curl1.val
                curl1 = curl1.next
            if curl2:
                carry += curl2.val
                curl2 = curl2.next
            curl.next = ListNode(carry % 10)
            curl = curl.next
            sum = carry // 10
        return dummy.next
    
    
        # if l1 == None and l2 == None and carry == 0:
        #     return None
        # s = carry
        # if l1:
        #     s += l1.val
        #     l1 = l1.next
        # if l2:
        #     s += l2.val
        #     l2 = l2.next

        # return ListNode(s % 10, self.addTwoNumbers(l1, l2, s // 10))        

    

        # if len(l1) == 1:
        #     return [0]
        # else:
        #     a = []
        #     for i in range(len(l1)):
        #         b = l1[i] + l2[i]
        #         if b >= 10:
        #             b = b - 10
        #         a.append(b)
        #     return a             



# @lc code=end



#
# @lcpr case=start
# [2,4,3]\n[5,6,4]\n
# @lcpr case=end

# @lcpr case=start
# [0]\n[0]\n
# @lcpr case=end

# @lcpr case=start
# [9,9,9,9,9,9,9]\n[9,9,9,9]\n
# @lcpr case=end

#

