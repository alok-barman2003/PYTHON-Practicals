# move all zero to the end

arr=[1, 2, 4, 5]
n=len(arr)
j=-1
for i in range(0, n):
     if (arr[i]==0):
          j=i
          break
if j != -1:
     for i in range (j+1, n):
           if (arr[i]!=0):
                arr[i],arr[j]=arr[j],arr[i]
                j+=1
print(arr)



