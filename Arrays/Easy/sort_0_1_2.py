# Better approach

# def sortArray(arr):
#     cnt0 = 0
#     cnt1 = 0
#     cnt2 = 0

#     for num in arr:
#         if num == 0:
#             cnt0 += 1
#         elif num == 1:
#             cnt1 += 1
#         else:
#             cnt2 += 1

#     for i in range(cnt0):
#         arr[i] = 0

#-----------------------------------------------------------------------------

# optimal approach 
# Dutch National Flag Problem (with 3 distinct values 0, 1, 2)
# Time Complexity: O(n) : one loop through the array
# Space Complexity: O(1) : no extra space used to store elements like in the previous two sum approach

class Solution:
    def sortColors(self, nums):
        low= 0
        mid= 0
        high= len(nums) - 1
        
        while mid <= high:
            if nums[mid] == 0:
                nums[mid], nums[low] = nums[low], nums[mid]
                low +=1
                mid +=1
            elif nums[mid] == 1:
                mid +=1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -=1
                
        return nums

obj = Solution()
nums = [0, 2, 1, 2, 0, 1]
sorted_nums = obj.sortColors(nums)
print("After sorting:", sorted_nums)
# Dutch National Flag Problem
