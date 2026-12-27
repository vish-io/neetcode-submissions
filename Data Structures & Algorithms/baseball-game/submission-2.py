class Solution:
    def calPoints(self, operations: List[str]) -> int:
        r = []
        for i in operations:
            if i == "+":
                r.append(r[-1]+r[-2])
            elif i == "D":
                r.append(2*r[-1])
            elif i=="C":
                r.pop()
            else:
                r.append(int(i))
        return sum(r)
