# 9. Given two sorted linked lists, merge them into a single sorted linked list.


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def merge(head1, head2):
    dummy = Node(0)
    tail = dummy
    while head1 and head2:
        if head1.data <= head2.data:
            tail.next = head1
            head1 = head1.next
        else:
            tail.next = head2
            head2 = head2.next
        tail = tail.next
    tail.next = head1 if head1 else head2
    return dummy.next

def display(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next
    print("NULL")

# Create two linked lists
a = Node(1)
a.next = Node(3)
a.next.next = Node(5)

b = Node(2)
b.next = Node(4)
b.next.next = Node(6)

# Merge and display
result = merge(a, b)
display(result)
