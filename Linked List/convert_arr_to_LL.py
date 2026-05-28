# Node class
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


# Function to convert array to linked list
def arr_to_ll(arr):  #sample arr = [10, 20, 30, 40, 50]
    # if not arr:          # if array is empty
    #     return None

    head = Node(arr[0])  # first element becomes head
    mover = head

    for i in range(1, len(arr)):
        temp = Node(arr[i])
        mover.next = temp
        mover = temp

    return head


# Function to print linked list
# def print_linked_list(head):
#     current = head
#     while current:
#         print(current.data, end=" -> ")
#         current = current.next
#     print("None")


# Driver code
arr = [10, 20, 30, 40, 50]
head = arr_to_ll(arr)
# print_linked_list(head)
print(head.data)