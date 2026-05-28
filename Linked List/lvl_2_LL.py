class Node:
    def __init__(self, data1, next1= None):
        self.data= data1
        self.next= next1

n= int(input("Enter the no of node you want: "))

print("Enter the Data one by one:  ")

for i in range (n):
    print("no is= ", i)    
    
    node= Node(int(input("Enter the Data:")))
    
# temp= node
# print(node.data)
# print(node.next)

# while temp is None:
#     print(temp.data)
#     temp.next= node
