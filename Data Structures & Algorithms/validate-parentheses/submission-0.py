class Solution:
    def isValid(self, s: str) -> bool:
        l = []
        d = {")":"(", "]":"[", "}": "{"}
        for i in s:
            if i not in d:
                l.append(i)
            elif l and l[-1]==d[i]:
                l.pop()
            else:
                return False
        return len(l)==0