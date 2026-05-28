# intersection of array

def common(arr1, arr2) :
    inter= []
    i = 0         # arr1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    j = 0         # arr2 = [2, 3, 4, 4, 5, 11, 12]
    while (i < len(arr1) and j < len(arr2)):
        if arr1[i] < arr2[j]:
            i+=1

        elif arr1[i] > arr2[j]:
           j+=1
        
        else :       # a[i]<b[j] -- i++ #b[j]<a[i] --j++
            inter.append(arr1[i])
            j+=1
            i+=1

    return inter

arr1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
arr2 = [2, 3, 4, 4, 5, 11, 12]
intersection = common(arr1, arr2)
print(intersection)