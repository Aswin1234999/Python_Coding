
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert(head, data):
    newNode = Node(data)

    if head is None:
        return newNode

    temp = head
    while temp.next:
        temp = temp.next

    temp.next = newNode
    return head

def reverse(head):
    prev = None
    curr = head

    while curr:
        nextNode = curr.next
        curr.next = prev
        prev = curr
        curr = nextNode

    return prev

def swap(head, a, b):
    if a == b:
        return head

    nodeA = None
    nodeB = None

    temp = head

    while temp:
        if temp.data == a:
            nodeA = temp

        if temp.data == b:
            nodeB = temp

        temp = temp.next

    if nodeA and nodeB:
        nodeA.data, nodeB.data = nodeB.data, nodeA.data

    return head

def display(head):
    temp = head

    while temp:
        print(temp.data, end=" -> ")
        temp = temp.next

    print("None")


head = None

head = insert(head, 101)
head = insert(head, 102)
head = insert(head, 105)
head = insert(head, 103)
head = insert(head, 104)
head = insert(head, 106)

print("Original list:")
display(head)

head = reverse(head)
print("Reversed list:")
display(head)

head = swap(head, 106, 105)
print("After swapping:")
display(head)
               


    