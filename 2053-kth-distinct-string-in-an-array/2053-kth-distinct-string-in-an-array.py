class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)

        for s, i in count.items():
            if i == 1:
                k -= 1
                if k == 0:
                    return s
        
        return ""