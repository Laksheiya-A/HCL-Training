# 6. Implement a simple text editor's Undo/Redo using stacks

# Problem: We need to build a mini text editor that supports the following operations:
# 1. Type a character (append it to the text)
# 2. Undo the last operation (remove last typed character)
# 3. Redo the last undone operation (re-add the last character that was undone)

# We need 2 stacks for this:
# 1. Undo Stack (ex: Past characters) : Stores the characters that have been typed. When a character is typed, it is pushed onto this stack. 
#                When an undo operation is performed, the last character is popped from this stack and removed from the text.
# 2. Redo Stack (ex: Future characters) : This stack keeps track of the characters that have been undone. 
#                When an undo operation is performed, the character that was removed from the text is pushed onto this stack. When a redo operation is performed, the last character is popped from this stack and re-added to the text. 



text = []   
undo_stack = []   
redo_stack = [] 

def type_character(ch): 
    text.append(ch) 
    undo_stack.append(ch)  
    redo_stack.clear() 
    
def undo():
    if undo_stack: 
        ch = undo_stack.pop()  
        text.pop()  
        redo_stack.append(ch)  

def redo():
    if redo_stack:
        ch = redo_stack.pop()  
        text.append(ch)  
        undo_stack.append(ch) 

def display():
    print("Current Text:", "".join(text))  

type_character('C')
type_character('A')
type_character('T')

display()  # Current Text: CAT

undo()
display()  # Current Text: CA

undo()
display()  # Current Text: C

redo()
display()  # Current Text: CA

redo()
display()  # Current Text: CAT 

undo()  # Current Text: CA  
type_character('R')

display()  # Current Text: CAR



# Time Complexity: O(1) for each operation (type, undo, redo, display)
# Space Complexity: O(n) where n is the number of characters typed in the editor. The space is used by the undo and redo stacks to store the history of typed and undone characters.
