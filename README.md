
# Python GUI Examples

A Python project with graphical user interface examples using Tkinter.

---

# show_text.py

A Tkinter program with a text entry box and a button that shows the text.

### How It Works

The program opens a 300x300 window with an entry box, a `Show Text` button, and a label. When the button is pressed, `button_pushed()` reads the text from the entry box with `entry_box.get()`, prints it to the console, and shows it in the label.

### Features

- Window with `tk.Tk()` and `geometry("300x300")`
- Text entry with `tk.Entry`
- Button with `tk.Button` and `command=button_pushed`
- Label updated with `label.config(text=txt)`
- Event loop with `root.mainloop()`

### How to Run

```bash
python show_text.py
```

### Example

Type `hello` in the entry box and press `Show Text`. The word `hello` appears in the window, and the console prints:

```
The text is hello
```

## Project Structure

```
.
├── show_text.py
└── README.md
```
