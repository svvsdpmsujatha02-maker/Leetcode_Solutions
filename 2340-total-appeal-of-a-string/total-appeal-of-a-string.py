class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ending = 0
        total = 0
        for i, ch in enumerate(s):
            ending += i - last.get(ch, -1)
            total += ending
            last[ch] = i
        return total
        