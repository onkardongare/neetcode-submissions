class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        if matrix and matrix[0] is None:
            return False

        for i in range(len(matrix)):
            low_val = matrix[i][0]
            high_val = matrix[i][len(matrix[i])-1]

            if low_val <= target and high_val >= target:
                low = 0
                high = len(matrix[i])-1

                while low <= high:
                    mid = (low + high) // 2
                    
                    if matrix[i][mid] == target:
                        return True
                    
                    elif matrix[i][mid] <= target:
                        low = mid + 1

                    else:
                        high = high -1

                return False
        return False

