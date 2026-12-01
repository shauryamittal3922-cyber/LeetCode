class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x, y):
            return x if y == 0 else gcd(y, x%y)
        def lcm(x, y):
            return x//gcd(x, y) * y
        
        x = lcm(a, b)
        y = lcm(a, c)
        z = lcm(b, c)
        w = lcm(x, c)

        low, high = 1, 2* 10**9

        while low < high:
            mid = low + (high - low)//2
            cnt = (mid//a + mid//b + mid//c - mid//x - mid//y - mid//z + mid//w)

            if cnt >= n:
                high = mid
            else:
                low = mid + 1
        
        return low