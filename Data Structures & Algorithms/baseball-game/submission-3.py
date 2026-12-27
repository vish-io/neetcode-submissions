class Solution:
    def calPoints(self, operations: List[str]) -> int:
        r = []
        t = 0
        for i in operations:
            if i == "+":
                s = r[-1]+r[-2]
                r.append(s)
                t+=s
            elif i == "D":
                s = 2*r[-1]
                r.append(s)
                t+=s
            elif i=="C":
                t -= r.pop()
            else:
                s= int(i)
                r.append(s)
                t+=s
        return t
