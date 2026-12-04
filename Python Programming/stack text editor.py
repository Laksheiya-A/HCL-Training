# Text-Editor using stack data structure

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