# Spiral Matrix
# Optimal approach
# Time Complexity: O(n x m) Because we visit every element of the matrix exactly once.
# Space Complexity: O(n × m) if we count the output list spiral_mtrx (it stores all elements).
#                   O(1) if we don’t count the output list (only a few variables are used).

class Solution(object):
    def spiralOrder(self, matrix):
        n= len(matrix) # row
        m= len(matrix[0]) #column
        spiral_mtrx= []
        topr= 0
        leftc= 0
        rightc= m-1
        bottomr= n-1 
        
        while(topr <= bottomr and leftc <= rightc ):
            for i in range(leftc, rightc + 1):
                spiral_mtrx.append(matrix[topr][i])
            topr +=1
            
            for i in range(topr, bottomr + 1):
                spiral_mtrx.append(matrix[i][rightc])
            rightc -=1
            
            if (topr <= bottomr):
                for i in range(rightc, leftc -1 , -1):
                    spiral_mtrx.append(matrix[bottomr][i])
                bottomr -=1
            if (leftc <= rightc):
                for i in range(bottomr, topr - 1, -1):
                    spiral_mtrx.append(matrix[i][leftc])
                leftc +=1
        return spiral_mtrx

obj= Solution()
mat = [[1,2,3,4],
       [5,6,7,8],
       [9,10,11,12]]
result= obj.spiralOrder(mat)
print(result)