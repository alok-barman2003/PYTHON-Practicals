# missing number brute force

arr1 = [ 3, 5]
n = len(arr1)

for i in range ( n+1):
    flag = 0
    for j in range (n):
        if i == arr1[j]:
          flag = 1
          break
    if flag == 0:
        print(i)


# optimal approach

# def missingNumber(a, N):
#     xor1 = 0
#     xor2 = 0

#     for i in range(N - 1):
#         xor2 = xor2 ^ a[i]  # XOR of array elements
#         xor1 = xor1 ^ (i + 1)  # XOR up to [1...N-1]
    
#     xor1 = xor1 ^ N  # XOR up to [1...N]

#     return xor1 ^ xor2  # the missing number


# def main():
#     N = 5
#     a = [0, 1, 2, 4, 5]
#     ans = missingNumber(a, N)
#     print("The missing number is:", ans)


# if __name__ == '__main__':
#     main()