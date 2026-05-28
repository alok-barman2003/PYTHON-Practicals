# Optimal approach
# Time Complexity: O(n)
# Space Complexity: O(1)    

class Solution():
    def leaders(self, arr):
        n= len(arr)
        majority= []
        max_elem= float('-inf')
        
        for i in range (n-1, -1, -1):
            if arr[i] > max_elem:
                majority.append(arr[i])
                max_elem= arr[i]
            
        return majority

obj= Solution()
arr= [10, 22, 12, 3, 0, 6]
obj.leaders(arr)
print("Leaders in the array are:", obj.leaders(arr))