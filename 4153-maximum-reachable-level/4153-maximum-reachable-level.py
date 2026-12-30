class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 70 and t >= fastRate:
            x += 1
            t -= fastRate
        
        while x < 100 and t >= slowRate:
            x += 1
            t -= slowRate
        
        return x