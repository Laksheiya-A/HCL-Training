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



text = []   # current text shown in the editor
undo_stack = []   # stores history of typed characters
redo_stack = []   # stores history of undone characters

# Type a character
def type_character(ch): 
    text.append(ch)  # add character to current text
    undo_stack.append(ch)  # add character to undo stack so that it can be undone later
    redo_stack.clear()   # clear redo stack because after typing a new character, we cannot redo any previous undone operations

# Undo operation
def undo():   
    if undo_stack:  # check if there is any character to undo
        ch = undo_stack.pop()   # if yes, pop the last character from undo stack
        text.pop()  # pop the last character from current text
        redo_stack.append(ch)   # push the undone character to redo stack so that we can redo it later

# Redo operation
def redo():
    if redo_stack:  # check if there is any character to redo
        ch = redo_stack.pop()   # if yes, pop the last character from redo stack
        text.append(ch)   # add the character back to current text
        undo_stack.append(ch)  # push the redone character back to undo stack so that we can undo it again later

# Display current text
def display():
    print("Current Text:", "".join(text))   # display the current text in the editor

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