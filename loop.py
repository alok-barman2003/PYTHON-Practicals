# i=1
# while(i<=100):
#     print(i)
#     i+=1


# i=100
# while(i>=1):
#     print(i)
#     i-=1

# i=1
# while(i<=10):
#     print(f"10 * {i} = {15*i}")
#     i+=1

# i=1
# while(i<=10):
#     print(f"{i} square root of 5 is {i**5}")
#     i+=1

#summation using loop

# arr=[]
# print(" Enter 5 Number for addition :")
# for i in range(5):
#      n=int(input())
#      arr.append(n)   
# print(arr)
# sum=0
# for i in range(5):

#    sum+=arr[i]
# print(sum)

# traverse in tuple
# tup=(10,20,30,40,50)
# print(tup)


# n=int(input("Enter total numbers :"))
# print("Enter all the one by one :")
# arr=[]
# for i in range (n):
#     n=int(input())
#     arr.append(n)
# print(arr)
# for i in range (5):
#     tup=tuple(arr)
# print(tup)
# occur=int(input("Enter the number to find the occurence :"))
# res=tup.count(occur)
# print(f" the selected {occur} is {res} times")

# to store element in list in a single line

# arr=[int(input()) for i in range (5)]
# print(arr)

# tup=(1,4,9,4,25,36,49,64,81,100)
# i=0
# print(tup)
# find=int(input("Enter the number to check in a tuple :"))
# found=False
# while (i<len(tup)):
#     if (find==tup[i]):
#         print(f"{find} is found in index {i+1}")
#         found=True
#         break
#     i+=1
# if not found:
#     print("Number not found in tuple")

# Usinf for loop


# for i in range (1,11):
#     print(i ** 2)

# tup=(1,4,9,16,25,36,49,64,81,100)
# print(tup)
# find=int(input("Enter number to check : "))
# found=False
# i=1
# for val in tup:
#     if (find==val):
#         print(f"number found in index {i}")
#         found=True
#     i+=1
# if not found:
#     print("number not found")

# find sum of n number

# n=int(input("Enter how many number you want to add :"))
# print("Enter number one by one :")
# arr=[]
# i=0
# sum=0
# while(i<n):
#     temp=int(input())
#     arr.append(temp)
#     sum+=arr[i]
#     i+=1
# print(arr)
# print(sum)

# factorial using loop

n=int(input("Enter number fot factorial :"))
arr=[]
i=1
fact=1
while(i<=n):
    fact=fact*i 
    i+=1
print("Factorial is :",fact)