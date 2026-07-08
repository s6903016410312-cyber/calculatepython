import tkinter as tk

# Function to add text to the display
def press(key):
    display.insert(tk.END, key)

# Function to clear the display
def clear():
    display.delete(0, tk.END)

# Function to calculate the result
def calculate():
    try:
        expression = display.get()
        result = str(eval(expression))
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Create the main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x450")
root.resizable(False, False)

# Display
display = tk.Entry(root, font=("Arial", 20), justify="right", bd=8)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Button layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        command = calculate
    else:
        command = lambda t=text: press(t)

    tk.Button(
        root,
        text=text,
        font=("Arial", 16),
        width=5,
        height=2,
        command=command
    ).grid(row=row, column=col, padx=5, pady=5)

# Clear button
tk.Button(
    root,
    text="Clear",
    font=("Arial", 16),
    width=24,
    height=2,
    bg="red",
    fg="white",
    command=clear
).grid(row=5, column=0, columnspan=4, padx=5, pady=10)

# Run the application
root.mainloop()