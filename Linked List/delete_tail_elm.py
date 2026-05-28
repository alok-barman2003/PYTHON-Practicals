class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
    
# Function to convert arr to linked list
def arr_to_ll(arr):
    head = Node(arr[0])
    mover = head
    
    for i in range (1, len(arr)):
        temp = Node(arr[i])
        mover.next = temp
        mover = temp
    return head

# Function to print linked list
def print_ll(head):
    mover = head
    
    while mover:
        print(mover.data, end = "->")
        mover = mover.next
    print("None")

# Function to delete tail element in linked list    
def del_tail_elmnt(head):
    temp = head
    
    if head == None or head.next == None:
        return None
    
    while temp.next.next != None:
        temp = temp.next
    
    temp.next = None 
    return head   

# Function to remove kth element in linked list
def remove_k_elmnt(head, n):
    if head == None:
        return head
    
    if n == 1:
        head = head.next
        return head
    
    cnt = 1
    temp = head
    prev = None
    
    while temp is not None:
        if cnt == n:
            prev.next = prev.next.next
            break
        prev = temp
        temp = temp.next
        cnt += 1
    return head
    
# Main Function    
arr = [10, 20, 30, 40, 50]
head = arr_to_ll(arr)
#print_ll(head)
#del_tail_elmnt(head)
print_ll(head)
head = remove_k_elmnt(head, 1)
print_ll(head)