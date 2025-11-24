#
# @lc app=leetcode.cn id=5 lang=python
# @lcpr version=30204
#
# [5] 最长回文子串
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s:
            return ''
        max_len = 0
        result = ''
        for i in range(len(s)):
            for j in range(i,len(s)):
                # 遍历 所有的段落
                substr = s[i:j+1]
                # 判断是否为回文 更新最大的回文数
                if substr == substr[::-1] and len(substr) > max_len:
                    max_len = len(substr)
                    result = substr
        return result

aa = Solution()
print(aa.longestPalindrome('addaffa'))                    
# @lc code=end



#
# @lcpr case=start
# "babad"\n
# @lcpr case=end

# @lcpr case=start
# "cbbd"\n
# @lcpr case=end

#

