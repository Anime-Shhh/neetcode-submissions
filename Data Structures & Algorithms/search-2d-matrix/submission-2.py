class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        h = len(matrix)
        w = len(matrix[0])

        r = (h * w) - 1
        l = 0

        while l <= r:
            ind = (l + r) // 2
            row = ind // w
            c = ind % w
            curr = matrix[row][c]

            if curr == target:
                return True
            elif curr < target:
                l = ind + 1
            else:
                r = ind - 1

        return False
