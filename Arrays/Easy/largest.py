# arr=[5,2,3,4,1]
# lrgest=arr[0]
# i=1
# print("hello")
# while (i<len(arr)):
#      if (arr[i]>lrgest):
#          lrgest=arr[i]
#      print(i)        
#      i+=1
# print("largest : ",lrgest)

arr=[]
def largest():
     
     n=int(input("Enter how many number you want in list :"))
     print("enter the number one by one :")
     i=0
     while ( i < n):
         temp=int(input())
         arr.append(temp)
         i+=1
     lrgest= arr[0]
     print (arr)
     for i in range (n):
         if ( arr[i] > lrgest):
             lrgest= arr[i]
     return lrgest

print("Enter 1 to find largest : ")
choose= int(input())
if (choose == 1):
    # result= largest()
    print(" Largest : ", largest())
else :
    print("Error")