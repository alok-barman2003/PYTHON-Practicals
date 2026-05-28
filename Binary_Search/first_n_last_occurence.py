# First and Last Occurence
# Optimal Approach
# Time complexity: O (log n)
# Space complexity: O (1)

class Solution(object):
    def searchRange(self, nums, target):
        f1= self.firstOccurence(nums, target)
        l1= self.lastOccurence(nums, target)
        if (f1 == -1):
            return [-1, -1]
        else:
            return [f1,l1]
        
    # Function to find first occurence
    def firstOccurence(self, nums, target):
        low= 0
        high= len(nums) - 1
        first= -1
        
        while(low <= high):
            mid= (low + high) // 2
            
            if (nums[mid] == target):
                first= mid
                high= mid - 1
            
            elif (nums[mid] < target):
                low= mid + 1
            
            else :
                high= mid - 1
        
        return first
    
    # Function to find last occurence
    def lastOccurence(self, nums, target):
        low= 0
        high= len(nums) - 1
        last= -1
        
        while(low <= high):
            mid= (low + high) // 2
            
            if (nums[mid] == target):
                last= mid
                low= mid + 1
            
            elif (nums[mid] < target):
                low= mid + 1
            
            else :
                high= mid - 1
        
        return last
    
obj= Solution()
arr = [5,7,7,8,8,10]
x = 8
result= obj.searchRange(arr, x)
print(result)


#-------------------------------------------------------------------------------------------
# DEMO

# def firstOccurence( nums, target):
#     low= 0
#     high= len(nums) - 1
#     first= -1
    
#     while(low <= high):
#         mid= (low + high) // 2
        
#         if (nums[mid] == target):
#             first= mid
#             high= mid - 1
        
#         elif (nums[mid] < target):
#             low= mid + 1
        
#         else :
#             high= mid - 1
    
#     return first

# def lastOccurence( nums, target):
#     low= 0
#     high= len(nums) - 1
#     last= -1
    
#     while(low <= high):
#         mid= (low + high) // 2
        
#         if (nums[mid] == target):
#             last= mid
#             low= mid + 1
        
#         elif (nums[mid] < target):
#             low= mid + 1
        
#         else :
#             high= mid - 1
    
#     return last

# arr = [5,7,7,8,8,10]
# x = 8
# f1= firstOccurence(arr, x)
# l1= lastOccurence(arr, x)
# def firstNlast(f1, l1):
#     if (f1 == -1):
#         return [-1, -1]
#     else:
#         return [f1,l1]

# print(firstNlast(f1, l1))