# arr=[3, 4, 5, 1, 2, 3, 2]
# n=len(arr)
# count=0
# for i in range (n):
#      if ( arr[i] >= arr[( i+1) % n] ): 
#           count+=1       
#      elif (count > 1) :
#           print("Error")
#           break
# else :
#       print("array is sorted ")

# rotate sorted array
# def arr_sort_rotated ():
#      arr=[]
#      inp=int(input("Enter how many number you want in list : "))
#      print("Enter the umber one by one")
#      for i in range (inp):
#          temp=int(input())
#          arr.append(temp)
#      count=0
#      for i in range (inp):
#           if ( arr[i] > arr[ ( i+1 ) % inp]):
#              count+=1
#      if (count > 1):
#          return False
#      else :
#          return True
     
# n=int(input("Enter 1 to check it's rotate sorted array or not :"))
# if (n == 1):
#     print(" Result :", arr_sort_rotated ())

# rotate the array by one element

# arr=[1, 2, 3, 4, 5, 6, 7]
# i=k=3
# temp=arr[:k+1]
# for i in range (i , len(arr)):
#      arr[i-k]= arr[k+1]
# arr.extend(temp)
# print(arr)

# class Solution:
#     def rotate(self, nums, k):
#         n = len(nums)
#         k = k % n  # Handle cases where k > n

#         def reverse(start, end):
#             while start < end:
#                 nums[start], nums[end] = nums[end], nums[start]
#                 start += 1
#                 end -= 1

#         reverse(0, n - 1)    # Step 1
#         reverse(0, k - 1)    # Step 2
#         reverse(k, n - 1)    # Step 3
