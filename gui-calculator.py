import tkinter as tk
from tkinter import messagebox

# function for do the calculation
def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        operation = operation_var.get()

        if operation == 'Add':
            result = num1 + num2
        elif operation == 'Subtract':
            result = num1 - num2
        elif operation == 'Multiply':
            result = num1 * num2
        elif operation == 'Divide':
            if num2 != 0:
                result = num1 / num2
            else:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
        else:
            messagebox.showerror("Error", "Invalid operation")
            return

        label_result.config(text=f"Result: {result}")
        
    except ValueError:
        messagebox.showerror("Error!", "Please enter valid numbers")

# create the main window        
root = tk.Tk()
root.title("Simple Calculator")


# entries for numbers
tk.Label(root, text="Number 1:").grid(row=0, column=0, padx=5, pady=5)
entry_num1 = tk.Entry(root)
entry_num1.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Number 2:").grid(row=1, column=0, padx=5, pady=5)
entry_num2 = tk.Entry(root)
entry_num2.grid(row=1, column=1, padx=5, pady=5)

# chose the operation
operation_var = tk.StringVar(value="Add")
tk.Label(root, text="Operation:").grid(row=2, column=0, padx=5, pady=5)
operations_menu = tk.OptionMenu(root, operation_var, "Add", "Subtract", "Multiply", "Divide")
operations_menu.grid(row=2, column=1, padx=5, pady=5)

# button for calculate
tk.Button(root, text="Calculate", command=calculate).grid(row=3, column=0, columnspan=2, pady=10)

# show the result
label_result = tk.Label(root, text="Result: ")
label_result.grid(row=4, column=0, columnspan=2, pady=10)

# run the main loop
root.mainloop()
