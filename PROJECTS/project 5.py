"""THIS IS MY FIFTH PYTHON PROJECT"""
#PROJECT NAME = DIGITAL CLOCK

import tkinter as tk
from time import strftime

root = tk.Tk()

def time():
    string = strftime('%H:%M:%S %p \n %D')
    label.config(text=string)
    label.after(1000,time)

label = tk.Label(root,font = ('Times New Roman',50,'bold'),background= 'orange',foreground='black')
label.pack(anchor='center')    

time()

root.mainloop()
