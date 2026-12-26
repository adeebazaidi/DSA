class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        s = set()

        for b in bulbs:
            if b in s:
                s.remove(b)
            else:
                s.add(b)

        return sorted(s)