class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next

# Function to convert array to linked list
def arr_to_ll(arr):
    head = Node(arr[0])
    mover = head
    
    for i in range(1, len(arr)):
        temp = Node(arr[i])
        mover.next = temp
        mover = temp
    return head

# Function to print linked list
def print_list(head):
    mover = head
    
    while mover:
        print(mover.data, end = "->")
        mover = mover.next
        
    print("None")
    
# Function to check node data is present in linked list or not
def elem_search_LL(head):
    n = int(input("Enter the number to check it's present or not: "))
    mover = head
    while mover:
        if (mover.data == n): return 1
        mover = mover.next
    return 0
        

arr = [10, 20, 30, 40]
head = arr_to_ll(arr)
res = print_list(head)
# n = int(input("Enter the number to check it's present or not: "))
check = elem_search_LL(head)
print(check)