#
# @lc app=leetcode.cn id=24 lang=python
# @lcpr version=30204
#
# [24] 两两交换链表中的节点
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# dummy list1 list2
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # # 递归
        # # 判断节点数量和终止条件 >=2
        # if not head or not head.next:
        #     return head
        
        # next_node = head.next # 找到新的head
        # head.next = self.swapPairs(next_node.next) # 对后面的节点实现递归
        # next_node.next = head
        # # 递归里的返回值
        # return next_node


        # 迭代法
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next
            # 交换
            prev.next = second
            first.next = second.next
            second.next = first
            
            prev = first
        return dummy.next



# @lc code=end



#
# @lcpr case=start
# [1,2,3,4]\n
# @lcpr case=end

# @lcpr case=start
# []\n
# @lcpr case=end

# @lcpr case=start
# [1]\n
# @lcpr case=end

#

