# for i in range(1, 1):
#     print(i)

# ls= [1,2,3,4]
# print(len(ls))

#--------------------------
# ls= [1,2,3,4,5,6]
# print(len(ls))
# n= len(ls)
# print((n//3) +1)
#--------------------------

# st= set()
# # st.update([1, 2, 2, 3, 3])
# temp=[1,2,3]
# st.update(temp)
# st.add((4,5))
# st.add(tuple(temp))

# print(st)
#----------------------------------

# nums1=[1, 2, 3, 0, 0, 0]
# nums2= [2, 3, 6]

# temp=[]
# temp= nums1[:3]
# print(temp)

# temp= nums1[:3] + nums2[:3]
# print(temp)

# temp.sort()
# for i in range(6):
#     nums1[i]= temp[i]
# print(temp)
# print(nums1)

# class Solution(object):
#     def merge(self, nums1, m, nums2, n):
#         temp= []
#         temp= nums1[:m] + nums2[:n]
#         temp.sort()
#         for i in range (m + n):
#             nums1[i]= temp[i]
#-------------------------------------------------------------

# n= 5
# print(n//2)

# arr= []
# mid= 1
# result1= arr[:mid]
# result2= arr[mid:]
# print (result1)
# print(result2)
#--------------------------------------------

# arr=[]
# temp= [1, 2, [2,3]]
# arr.extend(temp)
# print(arr)
#--------------------------------------------

# def team(skill: [int], n: int) -> int:
#     print(n)
#     print(skill)
# arr= [5, 3, 2, 4, 1]
# n= len(arr)
# team(arr, n)

# def team(arr) -> int:
#     n= len(arr)
#     print(n)
#     print(arr)
# arr= [5, 3, 2, 4, 1]
# team(arr)

# print(1//2)

def recursion(n):
    if n<=1:
        print(n)
        return 
    print(n)
    n= n-1
    recursion(n)
    print(n)
    return
recursion(5)