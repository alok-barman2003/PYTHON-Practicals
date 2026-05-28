# Optimal approach

class Solution(object):
    def longestConsecutive(self, nums):
        n= len(nums)
        if n == 0:
            return 0
        longest= 1
        st= set()
        
        # Put all the array elements into set
        for i in range(n):
            st.add(nums[i])
        
        # Find the longest sequence
        for item in st:
            if item -1 not in st:
                cnt = 1
                x= item
                while x +1 in st:
                    x +=1
                    cnt +=1
                    longest= max(longest, cnt)
        
        return longest        


obj= Solution()
nums= [102, 4, 100, 1, 101, 3, 2, 1, 1] 
longest_consecutive_length = obj.longestConsecutive(nums)
print("Length of the longest consecutive sequence is:", longest_consecutive_length)          

# Improved version

class Solution(object):
    def longestConsecutive(self, nums):
        if not nums:
            return 0
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                streak = 1
                while current + 1 in num_set:
                    current += 1
                    streak += 1
                longest = max(longest, streak)
        return longest    