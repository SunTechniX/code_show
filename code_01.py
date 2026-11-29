from tkinter import *

win = Tk()
win.title("Моя графическая программа")
can = Canvas(win, width=800, height=400, bg="lightcyan")
diag = 50

can.create_polygon((100, 300), (150, 200), (250, 200), (300, 300))
can.create_rectangle(50, 300, 400, 380 - diag // 2, fill="blue")
can.create_oval(100, 380 - diag, 100 + diag, 380, fill="lightgray")
can.create_oval(300, 380 - diag, 300 + diag, 380, fill="lightgray")
can.create_rectangle(0, 380, 800, 390, fill="darkgray")
can.pack(expand=True, fill=BOTH)
win.mainloop()
