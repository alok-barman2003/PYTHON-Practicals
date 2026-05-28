class Node: 
    def __init__(self, data, next = None):
        self.data = data
        self.next = None
        
# Function to convert arr to linked list        
def arr_to_LL(arr):
    head = Node(arr[0])
    mover = head
    
    for i in range(1, len(arr)):
        temp = Node(arr[i])
        mover.next = temp
        mover = temp
    return head

# Function to print linked list
def print_LL(head):
    mover = head
    
    while mover:
        print(mover.data, end = "->")
        mover = mover.next
    
    print("None") 
    
# Function to delete head node
def del_head(head):
    if head is None:
        return head
    
    temp = head
    head = temp.next
    
    return head

arr = [10, 20, 30, 40]
head = arr_to_LL(arr)
print(head.data)
list = print_LL(head)
head = del_head(head)
print(head.data)
list = print_LL(head)