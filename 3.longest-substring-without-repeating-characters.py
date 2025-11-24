#
# @lc app=leetcode.cn id=3 lang=python
# @lcpr version=30204
#
# [3] 无重复字符的最长子串
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
# class Solution(object):
#     def lengthOfLongestSubstring(self, s):
#         """
#         :type s: str
#         :rtype: int
#         """
#         sset = set()
#         ooc = 0
#         for i in range(len(s)):
#             sset = set()
#             sset.add(s[i])
#             rk = i+1
#             while rk < len(s):
#                 if s[rk] in sset:
#                     break
#                 sset.add(s[rk])
#                 rk += 1
#             ooc = max(ooc,rk-i)
#         return ooc

# a  = Solution()
# b = a.lengthOfLongestSubstring(s = 'abacdaef')
# print(b)



class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        start,end = 0,0
        lon  = 0
        text = set()
        while end < len(s):

            # 先判断右指针在不在窗口里,在的话需要更新左指针，不在继续滑动
            while s[end] in text:
                text.remove(s[start])
                start +=1
            text.add(s[end])
            end+=1
            lon = max(lon,end-start)
        return lon




# class Solution:
#     def lengthOfLongestSubstring(self, s):
#         """
#         :type s: str
#         :rtype: int
#         """
#         from collections import defaultdict
#         lookup = defaultdict(int)
#         start = 0
#         end = 0
#         max_len = 0
#         counter = 0
#         while end < len(s):
#             if lookup[s[end]] > 0:  # end 有没有重复
#                 counter += 1
#             lookup[s[end]] += 1
#             end += 1
#             while counter > 0:  # start 移动到没有重复
#                 if lookup[s[start]] > 1:
#                     counter -= 1
#                 lookup[s[start]] -= 1
#                 start += 1
#             max_len = max(max_len, end - start) # 没有重复的时候记录长度
#         return max_len


# @lc code=end



#
# @lcpr case=start
# "abcabcbb"\n
# @lcpr case=end

# @lcpr case=start
# "bbbbb"\n
# @lcpr case=end

# @lcpr case=start
# "pwwkew"\n
# @lcpr case=end

#

