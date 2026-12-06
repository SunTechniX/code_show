from tkinter import *

win = Tk()
can = Canvas(win, width=600, height=400, bg="lightcyan")
x, y, d = 350, 270, 40
can.create_rectangle(x, y, x + 200, y + 40, fill="green")
can.create_oval(x + 30, y + 20, x + 30 + d, y + 20 + d, fill="gray")
can.create_oval(x + 130, y + 20, x + 130 + d, y + 20 + d, fill="gray")
can.pack(expand=True, fill=BOTH)
win.mainloop()