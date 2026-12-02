from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("300x400")

entry = Entry(root,
              font=("Arial", 20),
              justify="right")

entry.pack(fill="both",
           ipadx=8,
           ipady=15,
           padx=10,
           pady=10)

def click(number):
    entry.insert(END, number)

def clear():
    entry.delete(0, END)

def calculate():

    result = eval(entry.get())

    entry.delete(0, END)

    entry.insert(END, result)

frame = Frame(root)
frame.pack()

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 0
col = 0

for button in buttons:

    if button == "=":

        btn = Button(frame,
                     text=button,
                     width=5,
                     height=2,
                     font=("Arial", 18),
                     command=calculate)

    else:

        btn = Button(frame,
                     text=button,
                     width=5,
                     height=2,
                     font=("Arial", 18),
                     command=lambda b=button: click(b))

    btn.grid(row=row,
             column=col,
             padx=5,
             pady=5)

    col += 1

    if col > 3:
        col = 0
        row += 1

clear_btn = Button(root,
                   text="Clear",
                   font=("Arial", 18),
                   command=clear)

clear_btn.pack(fill="both",
               padx=10,
               pady=10)

root.mainloop()