# Merge Overlapping Intervals

# Brute approach
# Time complexity: O(2N) + O(N*logN)
# Space complexity: O(N)

# class Solution(object):
#     def merge(self, intervals):
#         intervals.sort()
#         n= len(intervals)
#         result= []
             
#         for i in range(n):
#             start= intervals[i][0]
#             end= intervals[i][1]
            
#             if result and end <= result[-1][1]: # check for emptiness and whether the element is already present
#                 continue
            
#             for j in range(i+1, n):
#                 if intervals[j][0] <= end:
#                     end= max(end, intervals[j][1])
#                 else :
#                     break
            
#             result.append([start, end])
        
#         return result

# obj= Solution()
# arr = [[1, 3], [8, 10], [2, 6], [15, 18]]
# ans = obj.merge(arr)
# print("The merged intervals are:")
# for it in ans:
#     print(f"[{it[0]}, {it[1]}]", end=" ")
# print()

#-------------------------------------------------------------------------------------

# Optimal approach
# Time complexity: O(N*logN) + O(N)
# Space complexity: O(N)

class Solution(object):
    def merge(self, intervals):
        intervals.sort()
        n= len(intervals)
        result= []
        
        for i in range(n):
            if not result or intervals[i][0] > result[-1][1]:
                result.append(intervals[i])
            else :
                result[-1][1]= max(result[-1][1], intervals[i][1])
        
        return result

obj= Solution()
arr= [[1,4],[4,5]]
# arr = [[1, 3], [8, 10], [2, 6], [15, 18]]
ans = obj.merge(arr)
print("The merged intervals are:")
for it in ans:
    print(f"[{it[0]}, {it[1]}]", end=" ")
print()