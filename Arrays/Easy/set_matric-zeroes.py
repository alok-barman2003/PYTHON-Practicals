# def zeroMatrix(matrix, n, m):
#     row = [0] * n  # row array
#     col = [0] * m  # col array

#     # Traverse the matrix:
#     for i in range(n):
#         for j in range(m):
#             if matrix[i][j] == 0:
#                 # mark ith index of row wih 1:
#                 row[i] = 1

#                 # mark jth index of col wih 1:
#                 col[j] = 1

#     # Finally, mark all (i, j) as 0
#     # if row[i] or col[j] is marked with 1.
#     for i in range(n):
#         for j in range(m):
#             if row[i] or col[j]:
#                 matrix[i][j] = 0

#     return matrix


# if __name__ == "__main__":
# 	matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
# 	n = len(matrix)
# 	m = len(matrix[0])
# 	ans = zeroMatrix(matrix, n, m)

# 	print("The Final matrix is:")
# 	for row in ans:
# 	    for ele in row:
# 	        print(ele, end=" ")
# 	    print()

#-----------------------------------------------------------------------------------------------------------------------

# Optimal approach to set matrix zeroes
# Time Complexity: O(n * m) : two loops through the matrix because two-two loops are different size
# Space Complexity: O(1) : no extra space used to store elements like in the previous two sum approach just use one variable to mark 1st column
# Note: This approach uses the first row and first column of the matrix to mark which rows and columns should be set to zero.

class Solution(object):
    def setZeroes(self, matrix):
        n= len(matrix)       # rows size
        m= len(matrix[0])    # cols size
        col0= 1               # to mark 1st column
        
        # Step 1: Traverse the matrix and mark 1st row & col accordingly
        for i in range (n):
            for j in range (m):
                if matrix[i][j] == 0:
                    matrix[i][0]= 0
                    if j != 0:
                        matrix[0][j]= 0
                    else:
                        col0= 0
        
        # Step 2: Mark with 0 from (1,1) to (n-1, m-1)         
        for i in range (1, n):
            for j in range (1, m):
                if matrix[i][j] != 0:
                    if matrix[i] [0] == 0 or matrix[0][j] == 0:
                        matrix[i][j]= 0
                
        # Step 3: Finally mark the 1st col & then 1st row.From 1 st col because it wil not collide with 1st row and matrix 
        if matrix[0][0] == 0:
            for i in range (m):
                matrix[0][i]= 0
        if col0 == 0:
            for i in range (n):
                matrix[i][0]= 0
        
        return matrix
    
obj= Solution()
matrix = [[1, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 1]]
result= obj.setZeroes(matrix)
print("The Final matrix is:")
for row in result:
    for ele in row:
        print(ele, end=" ")
    print()