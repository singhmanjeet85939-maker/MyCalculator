
import tkinter as tk

root = tk.Tk()
root.title("My Calculator")
root.geometry("320x420")
root.resizable(False, False)

expression = ""

display = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bd=8
)
display.pack(fill="x", padx=10, pady=15, ipady=10)

def press(value):
    global expression

    if value == "C":
        expression = ""
        display.delete(0, tk.END)

    elif value == "=":
        try:
            result = eval(expression, {"__builtins__": {}}, {})
            expression = str(result)
            display.delete(0, tk.END)
            display.insert(0, expression)
        except Exception:
            expression = ""
            display.delete(0, tk.END)
            display.insert(0, "Error")

    else:
        expression += value
        display.delete(0, tk.END)
        display.insert(0, expression)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

for r, row in enumerate(buttons):
    for c, value in enumerate(row):
        btn = tk.Button(
            root,
            text=value,
            font=("Arial", 20),
            command=lambda v=value: press(v)
        )
        btn.grid(row=r, column=c, padx=5, pady=5,
                 sticky="nsew")

for i in range(4):
    root.grid_columnconfigure(i, weight=1)
    root.grid_rowconfigure(i, weight=1)

root.mainloop()

