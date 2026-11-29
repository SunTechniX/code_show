from tkinter import *

win = Tk()
win.title("Моя графическая программа")
can = Canvas(win, width=500, height=250, bg="lightcyan")
diag = 50
can.create_polygon((100, 100), (150, 50), (250, 50), (320, 100), fill="lightblue")
can.create_rectangle(50, 100, 400, 180 - diag // 2, fill="blue")
can.create_oval(100, 180 - diag, 100 + diag, 180, fill="lightgray")
can.create_oval(300, 180 - diag, 300 + diag, 180, fill="lightgray")
can.create_rectangle(0, 180, 500, 190, fill="darkgray")
can.pack(expand=True, fill=BOTH)
win.mainloop()
