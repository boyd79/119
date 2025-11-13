import tkinter as tk
from tkinter import ttk  


# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("500x300")


# Creates operation text box,creates a list, inserts the list’s values inside the dropdown box
tk.Label(root, text="Select Operation:").pack()
values=["Addition", "Subtraction", "Multiplication", "Division"]
operation_var = tk.StringVar()
operation_dropdown = ttk.Combobox(root, textvariable=operation_var, values=[values[0], values[1], values[2], values[3]], width=20)
operation_dropdown.pack()
operation_dropdown.current(0)


# Text boxes for each number
tk.Label(root, text="Enter first number:").pack()
entry1 = tk.Entry(root, width=50)
entry1.pack()


tk.Label(root, text="Enter second number:").pack()
entry2 = tk.Entry(root, width=50)
entry2.pack()


# Result display box
result_label = tk.Label(root, text="Result: ")
result_label.pack()


#Calculation function, checks what operation was selected and calculates accordingly, continuous loop
def calculate(num1,num2):
    attempts = 0
    global values
    while attempts < 1:
        operation = operation_var.get()
        attempts += 1
        if operation == values[0]:
                result = num1 + num2
        elif operation == values[1]:
                result = num1 - num2
        elif operation == values[2]:
                result = num1 * num2
        elif operation == values[3]:
            if num2 == 0:
                result_label.config(text="Error! Division by zero! ")
                return
            result = num1 / num2
        result_label.config(text=f"Result: {result}")
       
# Calculate button,contains parameter
calc_button = tk.Button(root, text="Calculate", command=lambda: calculate(float(entry1.get()),float(entry2.get())))
calc_button.pack()


#Creates the set of instructions to inform participant what to do
Instructions = tk.Label(
    root,
    text = (
        "Instructions:"
        " 1. Select an operation from the dropdown menu."
        "      2. Enter a number in each text box; decimals are allowed, fractions aren't."
        "                                                                                       3. Click the calculate button to see the result." 
    ),
      wraplength=400,  
    justify="left",        
)
Instructions.pack(pady=10)


root.mainloop()







