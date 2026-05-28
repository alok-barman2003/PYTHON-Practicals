# def sum(a,b):
#     return a + b
# a=int(input("enter first number :"))
# b=int(input("enter second number :"))

# result=sum(a, b)
# print(f"sum = ",result)

# def sum(a, b):
#     sum=a+b
#     print(sum)
#     return sum    if we don't use return it will not send the result value i.e 5
# result=sum(2, 3)
# print(result)  and it will not print the 5 it will show none .    it will print 5 for the inside 
                #  function not for the outside.

# def avg(a, b, c):
#     avgerage= (a + b + c)/3
#     return avgerage
# result=avg(10, 10, 10)
# print(result)

# To find average

# arr=[]
# def avg ():
# # arr=[]
#     n=int(input("Enter how many number you want to add :"))
#     print("Enter the numbers one by one :")
#     i= 0
#     sum= 0
#     while(i <n):
#         temp=int(input())
#         arr.append(temp)
#         sum+=arr[i]
#         i+=1
#     result=sum/n
#     return result

# inp=int(input("Enter 1 to find the average : "))
# if(inp==1):
#     average=avg()
#     print("Average : ",average)
# else:
#     print("For now just avg function works..")

# default function parameter

# def mul(a=2, b=3):
#     res=a * b
#     print(res)
#     return res
# mul()

# Recursion

# def fact(n):
#     if (n==1 or n==0):
#         return 1
#     return fact(n-1) * n
# print(fact(5))

# def sum(n):
#     if (n==0):
#         return
#     print(n)
#     return sum(n-1)
# sum(5)


arr=[1, 2, 3, 4, 5]
def list(arr, i):
    if (i>len(arr)-1):
        return
    print(arr[i])
    i+=1
    return list(arr, i)
list(arr, 0)