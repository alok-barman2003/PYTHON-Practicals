def second_largest ():
     arr=[1, 2, 3, 5, 6, 8, 7, 7]
     lrgest = sec_lrg = float('-inf')
     i=0
     while (i < len(arr)):
         if (arr[i] > lrgest):
             sec_lrg = lrgest
             lrgest = arr[i]
         elif (arr[i] > sec_lrg and arr[i] != lrgest):
             sec_lrg =  arr[i]
         i+=1
     print(sec_lrg)
     return sec_lrg

arr=[5, 3, 5, 6, 8, 7, 1, 7, 2, -1]
smllest = sec_smll = float('inf')
i=0
while (i < len(arr)):
     if (arr[i] < smllest):
         smllest = sec_smll
         sec_smll = arr[i]
     elif (arr[i] < sec_smll and arr[i] != smllest):
         sec_smll =  arr[i]
     i+=1
print(smllest)
print(sec_smll)

