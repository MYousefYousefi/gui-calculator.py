import tkinter as tk

def press(key):
    entry.insert(tk.END, key)
    
def clear():
    entry.delete(0, tk.END)
    
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
        
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x350")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 20), bd=2, relief=tk.RIDGE, justify="right")
entry.pack(fill="x", padx=10, pady=10)

buttons = [
    ("7", 0,0), ("8", 0,1), ("9", 0,2), ("+", 0,3),
    ("4", 1,0), ("5", 1,1), ("6", 1,2), ("-", 1,3),
    ("1", 2,0), ("2", 2,1), ("3", 2,2), ("*", 2,3),
    ("C", 3,0), ("0", 3,1), ("=", 3,2), ("/", 3,3) 
]

frame = tk.Frame(root)
frame.pack()

for text, row, col in buttons:
    if text == "=":
        btn = tk.Button(frame, text=text, width=5, height=2, font=("Arial", 14), command=calculate)
    
    elif text == "C":
        btn = tk.Button(frame, text=text, width=5, height=2, font=("Arial", 14), command=clear)
    
    else:
        btn = tk.Button(frame, text=text, width=5, height=2, font=("Arial", 14), command=lambda t=text: press(t))
        
    btn.grid(row=row, column=col, padx=5, pady=5)
    
root.mainloop()
