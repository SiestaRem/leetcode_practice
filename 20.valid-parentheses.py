#
# @lc app=leetcode.cn id=20 lang=python
# @lcpr version=30204
#
# [20] 有效的括号
#

# @lc code=start
class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        # 读懂题目后非常简单
        # a = {
        #     '[':']',
        #     '(':')',
        #     '{':'}'
        # }
        if len(s)%2 != 0:
            return False
        while '[]' in s or '{}' in s or '()' in s:
            s = s.replace('[]','').replace('{}','').replace('()','')
        if s == '':
            return True 
        else:
            return False
        
# aa = Solution()
# print(aa.isValid('{}'))
# @lc code=end



#
# @lcpr case=start
# "()"\n
# @lcpr case=end

# @lcpr case=start
# "()[]{}"\n
# @lcpr case=end

# @lcpr case=start
# "(]"\n
# @lcpr case=end

# @lcpr case=start
# "([])"\n
# @lcpr case=end

# @lcpr case=start
# "([)]"\n
# @lcpr case=end

#

