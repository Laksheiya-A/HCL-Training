# Circular Linked List 

# Given a circular linked list, split it into two equal halves. If the number of nodes is odd, split it into two nearly equal halves.
# First, understand what a circular linked list means.
# Unlike a normal linked list, the last node of a circular linked list points back to the first node instead of pointing to NULL.

# Approach: Slow and Fast Pointer Technique (tortoise and hare algorithm)
# We use two pointers:
# 1. slow – Moves one node at a time.
# 2. fast – Moves two nodes at a time.

# Steps:
# 1. Create two pointers, slow and fast, both pointing to the head.
# 2. Move slow one step forward.
# 3. Move fast two steps forward.
# 4. Continue until the fast pointer reaches the end of the circular linked list.
# 5. Find the starting node of the second half using slow.next.
# 6. Connect the last node of the first half back to the original head.
# 7. Connect the last node of the second half back to the second half's head.
# 8. Return both heads.


class Node:
    def __init__(self, data):  # Initialize a node with data and next pointer
        self.data = data
        self.next = None

# Split circular linked list
def split(head):
    if head is None or head.next == head:
        return head, None
    slow = fast = head
    while fast.next != head and fast.next.next != head:
        slow = slow.next
        fast = fast.next.next
    if fast.next.next == head:
        fast = fast.next
    head2 = slow.next
    slow.next = head
    fast.next = head2
    return head, head2

# Create circular linked list
def create_list(arr):
    head = Node(arr[0])
    temp = head
    for x in arr[1:]:
        temp.next = Node(x)
        temp = temp.next
    temp.next = head
    return head

# Display circular linked list
def display(head):
    if head is None:
        print("Empty")
        return
    temp = head
    while True:
        print(temp.data, end=" -> ")
        temp = temp.next
        if temp == head:
            break
    print("(back to head)")

# Main program
head = create_list([1, 2, 3, 4, 5])
head1, head2 = split(head)
print("First Half:")
display(head1)
print("Second Half:")
display(head2)
