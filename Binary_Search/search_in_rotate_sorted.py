# Search in rotate sorted array
# Time complexity: O (log n)
# Space complexity: O (1)

class Solution(object):
    def search(self, nums, target):
        low= 0
        high= len(nums) - 1
        
        while (low <= high):
            mid= (low + high)// 2
            
            if (nums[mid] == target): return mid
            
            # checking if the left side is sorted if it is then it's simply doing a binary search
            if (nums[low] <= nums[mid]):
                if (nums[low] <= target and target <= nums[mid]):
                    high= mid - 1
                else:
                    low= mid + 1
            
            # checking if the right side is sorted if it is then it's simply doing a binary search
            else:
                if (nums[mid] <= target and target <= nums[high]):
                    low= mid + 1
                else:
                    high= mid - 1
        
        return -1
    
obj= Solution()
arr = [4,5,6,7,0,1,2]
x = 6
result= obj.search(arr, x)
print(result) 