import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Welcome Message")
root.geometry("300x200")
tk.Label(root, text="Welcome to Python GUI").pack(pady=20)
root.mainloop()