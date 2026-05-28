# Merge sorted array without extra space
# Time complexity: O(min(m, n))+ O(n*log n) + O(m*log m) 
# Space complexity: O(1)
 
# class Solution(object):
#     def merge(self, nums1, m, nums2, n):
#         left= m-1
#         right= 0
        
#         while(left >= 0 and right < n):
#             if (nums1[left] > nums2[right]):
#                 nums1[left], nums2[right]= nums2[right], nums1[left]
#                 left -=1
#                 right +=1
#             else:
#                 break
        
#         nums1.sort()
#         nums2.sort()
        
#         return nums1, nums2


# obj= Solution()
# nums1 = [1,2,3,0,0,0]
# m = 3
# nums2 = [2,5,6]
# n = 3
# obj.merge(nums1, m, nums2, n)

# print("The merged arrays are:")
# print("arr1[] = ", end="")
# for i in range(m):
#     print(nums1[i], end=" ")
# print("\narr2[] = ", end="")
# for i in range(n):
#     print(nums2[i], end=" ")
# print()

#------------------------------------------------------------------------------------------------

# Merge sorted array in a single array
# Time complexity: O(m + n)
# Space complexity: O(m + n)

class Solution(object):
    def merge(self, nums1, m, nums2, n):
        left= 0
        right= 0
        sorted= []
        
        while(left < m and right < n) :
            if (nums1[left] <= nums2[right]):
                sorted.append(nums1[left])
                left +=1
            else:
                sorted.append(nums2[right])
                right +=1
            
        while (left < m):
            sorted.append(nums1[left])
            left +=1
        while (right < n):
            sorted.append(nums2[right])
            right +=1
        
        return sorted

obj= Solution()
nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3
result= obj.merge(nums1, m, nums2, n)

print("The merged arrays are:")
for i in range(len(result)):
    print(result[i], end=" ")
    
#----------------------------------------------------------------
# Solution by my own
# Time complexity: O(m + n) + O(n* log m)
# Space complexity: O(m + n)

class Solution(object):
    def merge(self, nums1, m, nums2, n):
        temp= []
        temp= nums1[:m] + nums2[:n]
        temp.sort()
        for i in range (m + n):
            nums1[i]= temp[i]
            
            
# n log n: when the log is tied to the same dataset size (like sorting n things).

# n log m: when the log comes from searching or updating in a different dataset of size m, 
# repeated n times.
#---------------------------------------------------------------------------