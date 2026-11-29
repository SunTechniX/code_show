from tkinter import *

win = Tk()
win.title("Моя графическая программа")
can = Canvas(win, width=800, height=400, bg="RED")

can.create_rectangle(10, 40, 600, 300, outline="green", fill="yellow", width=4)
kw, kh = 200, 200
can.create_oval(10, 40, 10 + kw, 40 + kh, width=4)
can.create_line(10, 40, 600, 300, width=4)
can.create_polygon(10, 10, 500, 50, 350, 280, outline="orange", width=4)

can.pack(expand=True, fill=BOTH)
win.mainloop()
