    
def lowerBound(nums, target) :
    n= len(nums)
    low= 0
    high= n-1
    ans= n
    
    while (low <= high):
        mid= (low + high)// 2
        
        if (nums[mid] >= target):
            ans= mid
            high= mid - 1
        else:
            low= mid + 1
    return ans

arr = [1, 2, 2, 4, 7]
x = 2
print("Lower Bound: ",lowerBound(arr, x))


def upperBound(nums, target) :
    n= len(nums)
    low= 0
    high= n-1
    ans= n
    
    while (low <= high):
        mid= (low + high)// 2
        
        if (nums[mid] > target):
            ans= mid
            high= mid - 1
        else:
            low= mid + 1
    return ans

arr = [1, 2, 2, 4, 7]
x = 2
print(upperBound(arr, x))