# Better approach
# from collections import Counter

# def majorityElement(arr):
#     # Size of the given array
#     n = len(arr)

#     # Count the occurrences of each element using Counter
#     counter = Counter(arr)

#     # Searching for the majority element
#     for num, count in counter.items():
#         if count > (n // 2):
#             return num

#     return -1

# arr = [2, 2, 1, 1, 1, 2, 2]
# ans = majorityElement(arr)
# print("The majority element is:", ans)
#---------------------------------------------------------------------------



# Moore’s Voting Algorithm
# it has 2 variables, one for candidate and one for count
# - Apply Moore's Voting Algorithm
# - Verify if the candidate (element/value) is the majority element
# Optimal approach
# Time Complexity: O(n) : one loop through the array
# Space Complexity: O(1) : no extra space used

class Solution(object):
    def majorityElement(self, nums):
        cnt= 0
        cnt1= 0
        el= None
        n= len(nums)
        
        for i in range (n):
            if cnt == 0:
                cnt= 1
                el= nums[i]
            elif el == nums[i]:
                cnt +=1
            else:
                cnt -=1
         
        for i in range (n):
            if el == nums[i]:
                cnt1 +=1
        
        if cnt1 > n // 2:
            return el
        
        return -1
             
obj= Solution()
nums = [2, 2, 1, 1, 1, 2, 2]
ans= obj.majorityElement(nums)
print("The majority element is :", ans)


# improve version of the above code

class Solution:
    def majorityElement(self, nums):
        # Phase 1: Find a candidate
        count = 0
        candidate = None
        for num in nums:
            if count == 0:
                candidate = num
                count = 1
            elif num == candidate:
                count += 1
            else:
                count -= 1

        # Phase 2: Verify the candidate
        if nums.count(candidate) > len(nums) // 2:
            return candidate
        return -1
