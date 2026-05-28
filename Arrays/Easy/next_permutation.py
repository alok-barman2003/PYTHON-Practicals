# Optimal approach
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution(object):
    def nextPermutation(self, nums):
        n= len(nums)
        index= -1
        
        # Step 1: Find the break point (the smallest one):
        for i in range (n-2, -1, -1):
            if nums[i] < nums[i+1]:
                index= i
                break
        
        if index == -1:
            nums.reverse()
            return nums
        
        # Step 2: Find the next greater element and swap it with nums[index]:
        for i in range (n-1, index, -1):
            if nums[i] > nums[index]:
                nums[index], nums[i]= nums[i], nums[index]
                break
        
        # # Step 3: Reverse the right half:
        nums[index +1 :]= reversed(nums[index +1 :])
        
        return nums

obj= Solution()
nums= [2, 1, 5, 4, 3, 0, 0]
next_permutation= obj.nextPermutation(nums)
print("Next permtation is:", next_permutation)