class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowL = len(matrix)
        colL = len(matrix[0])
        l = 0
        r = rowL * colL - 1

        while l <= r:
            m = (l+r)//2
            row = m // colL
            col = m % colL

            number = matrix[row][col]

            if number == target:
                return True
            elif number < target:
                l = m + 1
            else:
                r = m - 1

        return False
