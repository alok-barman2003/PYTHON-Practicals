# two sum using dictionarty where value and index are stored
# Time Complexity: O(n) : one loop through the array
# Space Complexity: O(n) : storing upto n elements in dictionary (mpp)

class Solution:
    def twosum(self, num, target):
        mpp= {}
        for i in range (len(num)):
            tnum= num[i]
            more_needed= target - tnum
            if more_needed in mpp:
                return [mpp[more_needed], i]
            mpp[tnum]= i
        return [-1, -1]
    
obj= Solution()
num= [2,7,11,3]
target = 14
print(obj.twosum(num, target))


# it can also be done using two pointers 
# first sort the array and then use two pointers from both ends
# Time Complexity: O(nlogn) : sorting the array
# Space Complexity: O(1) : no extra space used  