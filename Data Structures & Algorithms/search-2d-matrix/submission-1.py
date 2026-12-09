class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m = len(matrix)
        n = len(matrix[0])



        l = 0
        r = len(matrix) - 1
        res = -1


        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] > target:
                left = 0
                right = len(matrix[0]) - 1
                while left <= right:
                    middle = (left + right) //2
                    if matrix[mid][middle] == target:
                        return True
                    elif matrix[mid][middle] < target:
                        left = middle + 1
                    else:
                        right = middle - 1
                r = mid - 1
            else:
                left = 0
                right = len(matrix[0]) - 1
                while left <= right:
                    middle = (left + right) //2
                    if matrix[mid][middle] == target:
                        return True
                    elif matrix[mid][middle] < target:
                        left = middle + 1
                    else:
                        right = middle - 1
                l = mid + 1
        return False




