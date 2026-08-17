class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowl = 0
        rowr = len(matrix) - 1
        
        # Figure out which row our target might be in
        while rowl <= rowr:
            mid = (int)((rowl+rowr) / 2)
            if target == matrix[mid][0]:
                return True
            if target < matrix[mid][0]:
                rowr = mid-1
            else:
                rowl = mid+1

        rowl = rowr
        print(f"Row:", rowl)

        # Figure out if target is in row
        l = 0
        r = len(matrix[rowl]) - 1
        while l <= r:
            mid = (int)((l+r) / 2)
            print(mid)
            if matrix[rowl][mid] == target:
                return True
            if target < matrix[rowl][mid]:
                r = mid-1
            else:
                l = mid+1

        return False