class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        sparse = []
        lrow, hrow = 0, len(matrix) 
        lcol, hcol = 0, len(matrix[0])

        while lrow < hrow and lcol < hcol :
            for j in range(lcol, hcol):
                sparse.append(matrix[lrow][j])
            lrow += 1

            for j in range(lrow, hrow):
                sparse.append(matrix[j][hcol-1])
            hcol -= 1

            if lrow < hrow:
                for j in range(hcol-1, lcol-1, -1):
                    sparse.append(matrix[hrow-1][j])
                hrow -= 1

            if lcol < hcol:
                for j in range(hrow-1, lrow-1, -1):
                    sparse.append(matrix[j][lcol])
                lcol += 1
        return sparse