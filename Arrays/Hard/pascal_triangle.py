# import math

# def nCr(n, r):
#     res = 1
#     # calculating nCr:
#     for i in range(r):
#         res = res * (n - i)
#         res = res // (i + 1)
#     return res

# def pascalTriangle(n):
#     # printing the entire row n:
#     for c in range(1, n+1):
#         print(nCr(n-1, c-1), end=" ")
#     print()

# if __name__ == "__main__":
#     n = 5
#     pascalTriangle(n)
    
# #---------------------------------------------------------------------------
# Pascal Triangle
# Time complexity: O(n^2)
# Space complexity: O(n^2)
    
class Solution(object):
    def generate(self, numRows):
        pascal= []
        for i in range(numRows):
            pascal.append(self.generate_row(i+1))
        return pascal
    
    def generate_row(self, n):
        row= [1]
        ans= 1
        
        for i in range(1, n):
            ans *= (n - i)
            ans //= i
            row.append(ans)
        return row

obj=Solution()
print(obj.generate(6))
