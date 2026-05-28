# Rotate Image
# Time Complexity: O(n^2)
# Space Complexity: O(1)
        
class Solution(object):
    def rotate(self, matrix):
        n= len(matrix)
        m= len(matrix[0])
        
        # Transpose the array
        for i in range (n):
            for j in range (i+1, m):
                matrix[i][j], matrix[j][i]= matrix[j][i], matrix[i][j]
    
        # Reverse the array
        for i in range (n):
            matrix[i].reverse()
        
        return matrix
    
obj= Solution()
matrix=[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in range (len(matrix)):
    for j in range (len(matrix[0])):
        print(matrix[i][j], end=' ')
    print()
print('-----------------------------------------------------------')

result= obj.rotate(matrix)
for i in range (len(matrix)):
    for j in range (len(matrix[0])):
        print(matrix[i][j], end=' ')
    print()