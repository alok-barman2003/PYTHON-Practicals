# arr=[1, 20,  3, 10]
# big=arr[0]
# print(big)
# i=0
# while(i<len(arr)):
#     if(big<arr[i]):
#         big=arr[i]
#     i+=1
# print(big)

arr=[]
def avg ():
    n=int(input("Enter how many number you want to add :"))
    print("Enter the numbers one by one :")
    i= 0
    sum= 0
    while(i <n):
        temp=int(input())
        arr.append(temp)
        sum+=arr[i]
        i+=1
    result=sum/n
    return result

def lrg ():

    i=0
    n=int(input("HOw many number you want to add to array :"))
    print("Enter the number one by one :")
    while(i<n):
        temp=int(input())
        arr.append(temp)
        i+=1
    big=arr[0]
    j=0
    while (j<len(arr)):
        if (big<arr[j]):
            big=arr[j]
        j+=1  
    return big


print("Enter 1 to find the average : ")
print("Enter 2 to find the biggest element :")
inp=int(input())
if(inp==1):
    average=avg()
    print("Average : ",average)
elif(inp==2):
    largest=lrg()
    print("Biggest element is :",largest)
else:
    print("For not just two function is working .....")