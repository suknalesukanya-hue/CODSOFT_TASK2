import tkinter as tk

# ---------------- Window ----------------
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("380x560")
root.configure(bg="#1E1E2F")
root.resizable(False, False)

expression = ""

# ---------------- Functions ----------------
def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("")

def backspace():
    global expression
    expression = expression[:-1]
    display_var.set(expression)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")
        expression = ""

# ---------------- Display ----------------
title = tk.Label(
    root,
    text="🧮 Simple Calculator",
    font=("Segoe UI", 20, "bold"),
    bg="#1E1E2F",
    fg="#00E5FF"
)
title.pack(pady=15)

display_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Segoe UI", 24),
    justify="right",
    bd=0,
    bg="#2A2A40",
    fg="white",
    insertbackground="white"
)
display.pack(fill="x", padx=20, ipady=18, pady=10)

# ---------------- Button Style ----------------
btn_bg = "#3B3B5C"
btn_fg = "white"

def create_button(text, row, col, command, color=None):
    b = tk.Button(
        frame,
        text=text,
        font=("Segoe UI", 16, "bold"),
        width=5,
        height=2,
        bg=color if color else btn_bg,
        fg=btn_fg,
        relief="flat",
        activebackground="#5B5B8A",
        cursor="hand2",
        command=command
    )
    b.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")

    # Hover Effect
    def enter(e):
        b.config(bg="#6C63FF")

    def leave(e):
        b.config(bg=color if color else btn_bg)

    b.bind("<Enter>", enter)
    b.bind("<Leave>", leave)

# ---------------- Frame ----------------
frame = tk.Frame(root, bg="#1E1E2F")
frame.pack(pady=10)

# Row 1
create_button("C",0,0,clear,"#EF4444")
create_button("⌫",0,1,backspace,"#F59E0B")
create_button("%",0,2,lambda: press("%"),"#6366F1")
create_button("/",0,3,lambda: press("/"),"#6366F1")

# Row 2
create_button("7",1,0,lambda: press("7"))
create_button("8",1,1,lambda: press("8"))
create_button("9",1,2,lambda: press("9"))
create_button("*",1,3,lambda: press("*"),"#6366F1")

# Row 3
create_button("4",2,0,lambda: press("4"))
create_button("5",2,1,lambda: press("5"))
create_button("6",2,2,lambda: press("6"))
create_button("-",2,3,lambda: press("-"),"#6366F1")

# Row 4
create_button("1",3,0,lambda: press("1"))
create_button("2",3,1,lambda: press("2"))
create_button("3",3,2,lambda: press("3"))
create_button("+",3,3,lambda: press("+"),"#6366F1")

# Row 5
create_button("0",4,0,lambda: press("0"))
create_button(".",4,1,lambda: press("."))
create_button("=",4,2,calculate,"#10B981")

# Make '=' button wider
equal_btn = tk.Button(
    frame,
    text="=",
    font=("Segoe UI",16,"bold"),
    bg="#10B981",
    fg="white",
    relief="flat",
    cursor="hand2",
    command=calculate
)
equal_btn.grid(row=4,column=2,columnspan=2,sticky="nsew",padx=6,pady=6)

for i in range(5):
    frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    frame.grid_columnconfigure(i, weight=1)

root.mainloop()