# arr=[1, 1, 2, 2, 2, 3, 3]
# n=len(arr)
# i=j=0
# while (i < n-1):
#      if  (arr[i] != arr[i+1]):
#            arr[j] = arr[i]
#            j+=1
#      i+=1
# arr[j]=arr[-1]
# j+=1
# arr=arr[:j]
# print(arr)


# arr=[1, 1, 2, 2, 2, 3, 3]
# n=len(arr)
# i=1
# j=0
# while (i < n):
#      if ( arr[i] != arr[j]):
#            arr[j+1] = arr[i]
#            j+=1
#      i+=1
# j+=1
# arr=arr[:j]
# print(arr)

def rm_dup ():
     arr=[]
     n=int(input("How many number you want in list :"))
     print("Enter the number one by one :")
     for i in range (n):
          temp=int(input())
          arr.append(temp)
     print(arr)
     i=1
     j=0
     while (i < n):
         if ( arr[i] != arr[j]):
             j+=1
             arr[j] = arr[i]
         i+=1
     j+=1
     arr=arr[:j]
     print("K :",len(arr))
     return arr

inp=int(input("Enter 1 to remove duplicate from arr"))
if (inp == 1):
      print("Unique list :", rm_dup ())
else:
      print("Error")