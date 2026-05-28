# Binary Search
# Binary Search in Itertive 
# Time complexity: O log 2 (N)
    
class Solution(object):
    def search(self, nums, target):
        low= 0
        high= len(nums) - 1
        
        while (low <= high):
            mid= (low + high)// 2
            
            if (nums[mid] == target): return mid
            
            elif (target < nums[mid]): high= mid - 1
            
            else: low= mid + 1
        return -1

obj= Solution()
a = [3, 4, 6, 7, 9, 12, 16, 17]
target = 6
result= obj.search(a, target)
if result == -1:
    print("The target is not present.")
else:
    print("The target is at index:", result)
    

# Binary Search
# Binary Search in Recursive
# Time complexity:

def binarySearch(nums: [int], low: int, high: int, target: int):
    if low > high:
        return -1  # Base case
    
    # Perform the steps:
    mid = (low + high) // 2
    if nums[mid] == target:
        return mid
    elif target > nums[mid]:
        return binarySearch(nums, mid + 1, high, target)
    return binarySearch(nums, low, mid - 1, target)

def search(nums: [int], target: int):
    return binarySearch(nums, 0, len(nums) - 1, target)


class Solution(object):
    def search(self, nums, target):
        return self.binarySearch(nums, 0, len(nums) - 1, target)
    
    def binarySearch(self, nums, low, high, target):
        
        if low > high : return -1
        
        mid= (low + high) //2
        
        if nums[mid] == target: return mid

        elif target > nums[mid]:
            return self.binarySearch(nums, mid + 1, high, target)
        return self.binarySearch(nums, low, mid- 1, target)
    
obj= Solution()
a = [3, 4, 6, 7, 9, 12, 16, 17]
target = 6
result= obj.search(a, target)
if result == -1:
    print("The target is not present.")
else:
    print("The target is at index:", result)