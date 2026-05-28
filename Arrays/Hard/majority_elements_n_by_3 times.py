# Brute approach
# Time complexity: O(n^2)
# Space complexity: O(1) 

# from typing import List

# def majorityElement(v: List[int]) -> List[int]:
#     n = len(v) # size of the list
#     ls = [] # list of answers

#     for i in range(n):
#         # selected element is v[i]:
#         # Checking if v[i] is not already
#         # a part of the answer:
#         if len(ls) == 0 or ls[0] != v[i]:
#             cnt = 0
#             for j in range(n):
#                 # counting the frequency of v[i]
#                 if v[j] == v[i]:
#                     cnt += 1

#             # check if frquency is greater than n/3:
#             if cnt > (n // 3):
#                 ls.append(v[i])

#         if len(ls) == 2:
#             break

#     return ls


# arr = [11, 33, 33, 11, 33, 11]
# ans = majorityElement(arr)
# print("The majority elements are: ", end="")
# for it in ans:
#     print(it, end=" ")
# print()

#----------------------------------------------------------------------------------------------------

# Majority elements by n/3 times
# Optimal approach
# Time complexity: O(n)
# Space complexity: O(1)

class Solution(object):
    def majorityElement(self, nums):
        cnt1, cnt2= 0, 0
        el1, el2= 0, 0
        n= len(nums)
        
        for i in range(n):
            if (cnt1 == 0 and el2 != nums[i]):
                cnt1 +=1
                el1= nums[i]
            
            elif (cnt2 == 0 and el1 != nums[i]):
                cnt2 += 1
                el2= nums[i]
            
            elif (nums[i]== el1): cnt1 += 1
            
            elif (nums[i] == el2): cnt2 += 1
            
            else:
                cnt1 -= 1
                cnt2 -= 1
        
        ls= []
        cnt1, cnt2= 0, 0
        
        for i in range(n):
            if (el1 == nums[i]): cnt1 += 1
            
            elif (el2 == nums[i]): cnt2+= 1
        
        if (cnt1 > n//3): ls.append(el1)
        
        if (cnt2 > n//3): ls.append(el2)
        
        return ls

obj= Solution()
# arr= [1, 2]
arr= [0, 0, 0]
print('Majority element is: ', obj.majorityElement(arr))
