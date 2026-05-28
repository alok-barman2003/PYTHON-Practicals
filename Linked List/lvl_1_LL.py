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
    
# Function for the length of linked list
# def len_of_LL(head):
#     cnt = 0
#     mover = head
    
#     while mover:
#         cnt = cnt + 1
#         mover = mover.next
#     return cnt

arr = [10, 20, 30, 40]
head = arr_to_ll(arr)
res = print_list(head)
length = len_of_LL(head)
print(length)
