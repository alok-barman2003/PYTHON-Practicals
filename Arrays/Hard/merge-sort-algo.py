# Merge Sort
# Time complexity: O(n*log n)
# Space complexity: O(n*log n)

def merge_sort(arr):
    if len(arr) <= 1: return arr
    
    mid= len(arr)//2
    left= merge_sort(arr[ :mid])
    right= merge_sort(arr[mid: ])
    
    return merge(left, right)

def merge(left, right):
    merged= []
    i=j=0 
    
    while (i < len(left) and j < len(right)):
        if left[i] < right[j] :
            merged.append(left[i])
            i +=1
        else:
            merged.append(right[j])
            j +=1
    
    merged.extend(left[i: ])
    merged.extend(right[j: ])
    
    return merged

array1= [5, 3, 2, 4, 1]
array2= [5, 3, 2, 4, 4, 4, 1]
result= merge_sort(array2)
print(result)