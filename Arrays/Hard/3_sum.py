# Brute approach
# Time complexity: O(n^3)

# def triplet(n, arr):
#     st = set()

#     # check all possible triplets:
#     for i in range(n):
#         for j in range(i + 1, n):
#             for k in range(j + 1, n):
#                 if arr[i] + arr[j] + arr[k] == 0:
#                     temp = [arr[i], arr[j], arr[k]]
#                     temp.sort()
#                     st.add(tuple(temp))

#     # store the set elements in the answer:
#     ans = [list(item) for item in st]
#     return ans


# if __name__ == "__main__":
#     arr = [-1, 0, 1, 2, -1, -4]
#     n = len(arr)
#     ans = triplet(n, arr)
#     for it in ans:
#         print("[", end="")
#         for i in it:
#             print(i, end=" ")
#         print("]", end=" ")
#     print("\n")

#----------------------------------------------------------------------------------------
# Better approach
# Time coplexity: O(n^2)
# Space coplexity: O(n^2)

# class Solution(object):
#     def threeSum(self, nums):
#         st= set()
        
#         for i in range(len(nums)):
#             hashset= set()
#             for j in range (i+1, len(nums)):
#                 third= -(nums[i] + nums[j])
                
#                 if third in hashset:
#                     temp= [nums[i], nums[j], third]
#                     temp.sort()
#                     st.add(tuple(temp))
#                 hashset.add(nums[j])
        
#         result = [list(triplet) for triplet in st]
#         return result

# obj= Solution()
# arr=[-1,0,1,2,-1,-4]
# print('Result: ', obj.threeSum(arr))

#--------------------------------------------------------------------------------------------
# Optimal approach
# Time Complexity: O(n²) + O(n log n) = O(n²)
# Space Complexity: O(1)

class Solution(object):
    def threeSum(self, nums):
        n= len(nums)
        nums.sort()
        result= []
        
        for i in range(n):
            if i != 0 and nums[i] == nums[i-1]: continue
            
            j= i+1
            k= n-1
            
            while (j < k):
                total= nums[i] + nums[j] + nums[k]
                if total < 0:
                    j +=1
                    
                elif total > 0:
                    k -=1
                
                else:
                    temp=[nums[i], nums[j], nums[k]]
                    result.append(temp)
                    j +=1
                    k -=1
                    # To remove duplicate
                    while (j<k and nums[j] == nums[j-1]): j+=1
                    while (j<k and nums[k] == nums[k+1]): k-=1
        
        return result

obj= Solution()
arr=[-1,0,1,2,-1,-4]
print('Result: ', obj.threeSum(arr))