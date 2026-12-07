# doubly linked list

# Given a sorted doubly linked list and a target sum, find all pairs of nodes in the list whose values add up to the target sum.

class Node:
  def __init__(self,data): 
    self.data=data
    self.next=None
    self.prev=None

def find_pairs(head,target):
  pairs=[]
  if head is None:
    return pairs
  left=head
  right=head
  while right.next is not None:
    right=right.next
  while left!=right and left.prev!=right:
    total=left.data+right.data
    if total==target:
      pairs.append((left.data,right.data))
      left=left.next
      right=right.prev
    elif total<target:
      left=left.next
    else:
      right=right.next
  return pairs

def display(head):
  current=head
  while current is not None:
    print(current.data,end="-><-")
    current=current.next
  print("None")
head=Node(1)
a=Node(2)
b=Node(3)
c=Node(4)
d=Node(5)
e=Node(6)
f=Node(8)
head.next=a
a.next=b
b.next=c
c.next=d
d.next=e
e.next=f
a.prev=head
b.prev=a
c.prev=b
d.prev=c
e.prev=d
f.prev=e
target=10
print("Doubly linked list:")
display(head)
print("target sum:",target)
result=find_pairs(head,target)
print("Pairs that contain target value:")
for pair in result:
  print(pair)