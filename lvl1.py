# a=int(input("enter 1st number :"))
# b=int(input("enter 2nd number :"))
# print("sum :",a+b)

#square
# a=float(input("enter side of a square  :"))

# print("area :",a**2)

#avg of float 
# a=float(input("enter 1st number :"))
# b=float(input("enter 2nd number :"))

# print("avg :", (a+b)/2)

# #greater number 
# a=int(input("enter 1st number :"))
# b=int(input("enter 2nd number :"))

# print("greater",a>b)

#string
# a=input("enter your name :")
# print(a)
# print(len(a))

# a=("$ is an currency of america $$:")
# print(a.count("$"))

# n=int(input("enter a number :"))

# if(n%2==0):
#     print(f"{n} is even")

# else:
#     print(f"{n} is odd")

# a=int(input("enter 1st number :"))
# b=int(input("enter 2nd number :")) 
# c=int(input("enter 3rd number :"))

# if(a>b and a>c):
#     print(f"{a} is greater ")

# elif(b>c):
#     print(f"{b} is greater ")

# else:
#     print(f"{c} is greater ")

# a=int(input("enter 1st number :"))

# if(a%7==0):
#     print(f"{a} is multiple of 7")

# else:
#     print(f"{a} is not multiple of 7")

n=int(input("enter a no: "))
a=0

while n>0:
    n=n%10
    a=a+(n**3)
    n=n//10

print(a)