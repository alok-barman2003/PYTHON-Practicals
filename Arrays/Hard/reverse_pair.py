# Reverse Pairs
# Optimal Approach
# Time complexity: O(n* log n)
# Space complexity: O(n)    

class Solution(object):
    def reversePairs(self, nums):
        return self.mergeSort(nums, 0, len(nums) - 1)
    
    def mergeSort(self, arr, low, high):
        cnt= 0
        if low >= high:
            return cnt
        
        mid= (low + high) // 2
        
        cnt += self.mergeSort(arr, low, mid)
        cnt += self.mergeSort(arr, mid + 1, high)
        cnt += self.countPairs(arr, low, mid, high)
        
        self.merge(arr, low, mid, high)
        
        return cnt
    
    def countPairs(self, arr, low, mid, high):
        cnt= 0
        right= mid + 1
        
        for i in range (low, mid + 1):
            while right <= high and arr[i] > 2 * arr[right] :
                right += 1
            cnt += right - (mid + 1)
        
        return cnt
    
    def merge(self, arr, low, mid, high) :
        temp= []
        start= low
        right= mid + 1
        
        while low <= mid and right <= high :
            if arr[low] <= arr[right]:
                temp.append(arr[low])
                low += 1
            else :
                temp.append(arr[right])
                right += 1
        
        while low <= mid :
            temp.append(arr[low])
            low += 1
        
        while right <= high :
            temp.append(arr[right])
            right += 1
            
        for i in range (start, high + 1):
            arr[i]= temp[i - start]
            
obj= Solution()
nums= [1, 3, 2, 3, 1]
result= obj.reversePairs(nums)
print(result)