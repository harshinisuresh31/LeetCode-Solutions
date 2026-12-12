class Solution(object):
    def firstUniqChar(self, s):
        empty = []
        for i in range (len(s)):
            if s[i] not in empty and s[i] not in s[i+1:]:
                return i
            empty.append(s[i])
        return -1
                