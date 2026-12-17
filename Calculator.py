import tkinter as tk


def press(key):
  current = display_var.get()
  if current == "Error":
    display_var.set(str(key))
  else:
    display_var.set(current + str(key))


def clear():
  display_var.set("")


def backspace():
  current = display_var.get()
  if current != "Error":
    display_var.set(current[:-1])


def evaluate():
  expression = display_var.get()
  try:
    # Evaluate the math expression safely
    result = str(eval(expression))
    display_var.set(result)
  except Exception:
    display_var.set("Error")


# Set up the main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")
root.resizable(False, False)
root.configure(bg="#222222")

# Display screen
display_var = tk.StringVar()
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 24),
    bd=0,
    bg="#333333",
    fg="white",
    justify="right",
    state="readonly",
    readonlybackground="#333333",
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

# Button layout (text, row, column)
buttons = [
    ("C", 1, 0),
    ("⌫", 1, 1),
    ("/", 1, 2),
    ("*", 1, 3),
    ("7", 2, 0),
    ("8", 2, 1),
    ("9", 2, 2),
    ("-", 2, 3),
    ("4", 3, 0),
    ("5", 3, 1),
    ("6", 3, 2),
    ("+", 3, 3),
    ("1", 4, 0),
    ("2", 4, 1),
    ("3", 4, 2),
    ("=", 4, 3),
    ("0", 5, 0),
    (".", 5, 1),
]

# Create and place buttons
for text, row, col in buttons:
  if text == "=":
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 18, "bold"),
        bg="#ff9500",
        fg="white",
        bd=0,
        command=evaluate,
    )
    btn.grid(row=row, column=col, rowspan=2, padx=5, pady=5, sticky="nsew")
  elif text == "C":
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 18),
        bg="#a5a5a5",
        fg="black",
        bd=0,
        command=clear,
    )
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
  elif text == "⌫":
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 18),
        bg="#a5a5a5",
        fg="black",
        bd=0,
        command=backspace,
    )
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
  elif text == "0":
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 18),
        bg="#505050",
        fg="white",
        bd=0,
        command=lambda t=text: press(t),
    )
    btn.grid(row=row, column=col, columnspan=2, padx=5, pady=5, sticky="nsew")
  elif text == ".":
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 18),
        bg="#505050",
        fg="white",
        bd=0,
        command=lambda t=text: press(t),
    )
    btn.grid(row=row, column=2, padx=5, pady=5, sticky="nsew")
  else:
    bg_color = "#ff9500" if text in {"/", "*", "-", "+"} else "#505050"
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 18),
        bg=bg_color,
        fg="white",
        bd=0,
        command=lambda t=text: press(t),
    )
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

# Make grid cells expand evenly
for i in range(6):
  root.grid_rowconfigure(i, weight=1)
for j in range(4):
  root.grid_columnconfigure(j, weight=1)

# Start the app
root.mainloop()
