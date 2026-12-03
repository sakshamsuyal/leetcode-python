class Solution(object):
    def countSegments(self, s):
        """
        :type s: str
        :rtype: int
        """
        word = s.split()
        return len(word)