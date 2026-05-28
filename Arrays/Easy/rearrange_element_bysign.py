# Optimal approach
# Time Complexity: O(n)
# Space Complexity: O(n)
            
class Solution(object):
    def rearrangeArray(self, nums):
        rearranged= [0] * len(nums)
        pindex, nindex= 0, 1
        
        for i in range (len(nums)):
            if nums[i] > 0:
                rearranged[pindex]= nums[i]
                pindex +=2
            else:
                rearranged[nindex]= nums[i]
                nindex +=2
        
        return rearranged

obj= Solution()
nums = [3, -2, 1, -5, 2, -4]
rearranged_nums = obj.rearrangeArray(nums)
print("Rearranged array:", rearranged_nums)