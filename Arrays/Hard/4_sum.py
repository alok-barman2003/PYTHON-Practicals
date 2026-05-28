# Optimal approach
# Time complexity: O(n^3)
# Space complexity: O(1)
    
    
class Solution(object):
    def fourSum(self, nums, target):
        
        n= len(nums)
        nums.sort()
        result= []
        
        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]: continue
            
            for j in range(i+1, n):
                if j > i+1 and  nums[j] == nums[j-1]: continue
                
                k= j+1
                l= n-1
                while(k < l):
                    sum= nums[i] + nums[j] + nums[k] + nums[l]
                    
                    if (sum == target):
                        temp=[nums[i], nums[j], nums[k], nums[l]]
                        result.append(temp)
                        k +=1
                        l -=1
                        
                        while (k < l and nums[k] == nums[k-1]): k +=1
                        while (k < l and nums[l] == nums[l+1]): l -=1
                    
                    elif sum < target: k +=1
                    else: l -=1
        
        return result

obj= Solution()
arr= [4, 3, 3, 4, 4, 2, 1, 2, 1, 1]
target= 9               
print("Result: ",obj.fourSum(arr,target)) 