class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        i = 1
        res = []
        while i<=numRows:
            if i == 1:
                res.append([1])
            elif i == 2:
                res.append([1,1])
            elif i>=3:
                niu = [0]*i
                niu[0] = res[-1][0]
                niu[-1] = res[-1][-1]
                for j in range(i-2):
                    niu[j+1] = res[-1][j]+res[-1][j+1]
                res.append(niu)
            i+=1
        return res