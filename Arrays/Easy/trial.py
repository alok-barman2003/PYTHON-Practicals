# matrx= [[1, 2, 3]]

# print(matrx)
# matrx[0].reverse()
# print(matrx)

# arr= [1,2,3,4,5]
# n= len(arr)
# m= 0
# for i in range (n, 0, -1):
#     print(i)

arr= [1, 2, 3, 4, 5]
dic= {}
sum= 0
for i in range (len(arr)):
    sum += arr[i]
    dic[arr[i]]= sum
print(arr)
print(dic)