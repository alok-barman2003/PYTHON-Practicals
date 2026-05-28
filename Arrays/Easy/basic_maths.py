# count number of digit

# n = int(input("Enter a nmber :")) # n= 234
# count = 0
# i= 0

# while (n > 0):
#     rm = n%10
#     count+=1
#     n = n//10
#     i+=1
#                     # Time complexity is bigO (log base(10) N)  // since n is divided by 10
# print(f"{count} digits")


#------------------------------------------------------------------------------------

# reverse a number

# def reverse(n):
#     i= 0
#     rev = 0
#     int_min= -2 ** 31
#     int_max= 2 ** 31 -1

#     sign = -1 if n<0 else  1
#     n = abs(n)

#     while ( n>0 ):
#         rev = rev*10 + n%10
#         n//=10
#     rev= rev * sign

#     if rev < int_min or rev > int_max:
#         return 0
#     return rev

# n =int(input("Enter a number :"))
# print("Reverse number is :" ,reverse(n))

#------------------------------------------------------------------------------------


# # palindrome number
# class Solution:
#     def palindrome(self, n):
#         original= n
#         i= 0
#         rev = 0
#         int_min= -2 ** 31
#         int_max= 2 ** 31 -1

#         if n<0:
#             return False

#         while ( n>0 ):
#             rev = rev*10 + n%10
#             n//=10

#         if rev < int_min or rev > int_max:
#             return 0
#         return original == rev

# obj = Solution()

# print("Palindrome :" ,obj.palindrome(1231))

#------------------------------------------------------------------------------------

# armstrong number

# def armstrong (n):

#     arms= 0
#     i= 0
#     while (n > 0):
#         rm= n%10
#         arms= rm ** 3 + arms
#         n//=10
#         i+=1
#     return arms==temp


# n=int(input("Enter a number :"))
# temp= n

# if armstrong(n):
#     print(f"{temp} is armstrong number")
# else:
#     print(f"{temp} is not armstrong")


#------------------------------------------------------------------------------------

# print all divisor 
# brute approach

# def divisor(n):
#     print("All the divisor are :")
#     for i in range (1, n+1):
#         if n%i ==0:
#             print(i)
# n=int(input("Enter a number :"))
# divisor(n)

#------------------------------------------------------------------------------------

# import math

# def findDivisors(n):
#     # Initialize an empty
#     # list to store the divisors
#     divisors = [] 

#     # Iterate up to the square
#     # root of n to find divisors
#     # Calculate the square root of n
#     sqrtN = int(math.sqrt(n)) 
    
#     # Loop from 1 to the
#     # square root of n
#     for i in range(1, sqrtN + 1): 
#         # Check if i divides n
#         # without leaving a remainder
#         if n % i == 0: 
#             # Add divisor i to the list
#             divisors.append(i) 

#             # Add the counterpart divisor
#             # if it's different from i
#             if i != n // i:
#                 # Add the counterpart
#                 # divisor to the list
#                 divisors.append(n // i) 
    
#     # Return the list of divisors
#     return divisors 

# if __name__ == "__main__":
#     number = 12
#     divisors = findDivisors(number)

#     print("Divisors of", number, "are:", end=" ")
#     for divisor in divisors:
#         print(divisor, end=" ")
#     print()

#------------------------------------------------------------------------------------

import math

def divisor(n):
    div= []

    sqrtn= int(math.sqrt(n))

    for i in range(1, sqrtn + 1):
        if n%i == 0:
            div.append(i)
            if i != n//i:
                div.append(n//i)
    return div

if __name__== "__main__":
    n= int(input("Enter a number:"))
    divisors= divisor(n)
    print(f"Divisors of {n} are :")
    for i in divisors:
        print(i)