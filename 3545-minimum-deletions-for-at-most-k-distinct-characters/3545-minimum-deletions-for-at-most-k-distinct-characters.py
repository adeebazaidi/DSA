class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = list(Counter(s).values())
        freq.sort()

        d = max(0, len(freq) - k)

        return sum(freq[:d])
