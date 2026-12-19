class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        result = [0] * (2 * len(nums))
        result = nums * 2
        return result
