class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n+1)

        for i in range(n):
            if lights[i] > 0:
                diff[max(0, i - lights[i])] += 1
                diff[min(n, i + lights[i] + 1)] -= 1

        for i in range(1, n):
            diff[i] += diff[i-1]

        bulbs = 0
        i = 0

        while i < n:
            if diff[i] == 0:
                bulbs += 1
                i += 3
            else:
                i += 1
        
        return bulbs