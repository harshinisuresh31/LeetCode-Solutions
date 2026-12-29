class Solution(object):
    def isPalindrome(self, s):
        box = []
        for i in range (len(s)):
            if s[i].isalnum():
                box.append(s[i].lower())

        return box == box[::-1]