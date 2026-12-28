import tkinter as tk

root = None
entry_box = None
label = None

def button_pushed():
    txt = entry_box.get()
    print("The text is %s" % txt)
    label.config(text=txt)

def create_box(parent):
    global entry_box
    entry_box = tk.Entry(parent)
    entry_box.pack()

def main():
    global root, label
    root = tk.Tk()
    root.geometry("300x300")

    create_box(root)

    my_button = tk.Button(root, text="Show Text", command=button_pushed)
    my_button.pack()

    label = tk.Label(root, text="")
    label.pack()

    root.mainloop()

main()
