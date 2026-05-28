# Linked list
class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
    
# Convert arr to linked list
def arr_to_LL(arr):
    head = Node(arr[0])
    mover = head
    
    for i in range (1, len(arr)):
        temp = Node(arr[i])
        mover.next = temp
        mover = temp
        
    return head

# Function to print linked list
def print_LL(head):
    mover = head
    
    while mover:
        print(mover.data, end= "->")
        mover = mover.next
    print("None")

# Function to delete head element
def del_head_elem(head):
    if head is None:
        return head
    
    temp = head
    head = temp.next
    
    return head

# Function to delete tail element
def del_tail_elem(head):
    temp = head
    
    while temp.next.next != None:
        temp = temp.next
        
    temp.next = None
    return head

# Function to find length of Node
def len_node(head):
    mover = head
    cnt = 0
    
    while mover:
        mover = mover.next
        cnt += 1
    print(cnt)
    
# Function to check data in the linked list
def elem_check(head, x):
    # n = int(input("Enter the data to check it's present or not: "))
    mover = head
    
    while mover:
        if (mover.data == x) : return 1
        
        mover = mover.next
    
    return 0

# Main function
arr = [10, 20, 30, 40, 50]
head = arr_to_LL(arr)
print_LL(head)
# head = del_head_elem(head)
# print_LL(head)
head = del_tail_elem(head)
print_LL(head)
# len_node(head)
n = int(input("Enter the data to check it's present or not: "))
elem_check(head, n)