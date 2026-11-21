class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        ans = []
        stack = []
        mapping = {}
        for num in nums2:
            while stack  and num>stack[-1]:
                x =  stack.pop()
                mapping[x] = num
            stack.append(num)
        while stack:
            x = stack.pop()
            mapping[x] = -1
        for n in nums1:
            ans.append(mapping[n])
        return ans