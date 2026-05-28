# class solution:
#     def findMaxConsecutiveOnes(self, nums):
#        max_count= 0
#        count= 0
        
#        for i in range (len(nums)):
#            if nums[i] == 1:
#                count +=1
#                max_count =max(max_count, count)
               
#            else:
#                count = 0
                
        
#        return max_count
    
# obj= solution()
# nums= [1,1,0,1,1,1]
# print(obj.findMaxConsecutiveOnes(nums))

# Finding single number

# class Solution(object):
#     def singleNumber(self, nums):
#         Xor= 0
#         for i in range (len(nums)):
#             Xor= Xor ^ nums[i]

#         return Xor
    
# obj= Solution()
# nums= [4,1,2,1,2]
# print(obj.singleNumber(nums))

