import tkinter as tk

window = tk.Tk()
window.title("My First GUI App")

label = tk.Label(window, text="Hello, BudgetBuddy!")
label.pack()

button = tk.Button(window, text="Click Me", command=lambda: print("'Button clicked!"))
button.pack()

window-mainloop()