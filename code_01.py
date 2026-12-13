from tkinter import *


class Car:

    def __init__(self):
        x, y, d = 50, 100, 50
        p1 = can.create_polygon((x + 50, y), (x + 100, y - 50),
                                (x + 200, y - 50), (x + 280, y),
                                fill="lightblue")
        p2 = can.create_rectangle(x, y, x + 350, y + 80 - d // 2, fill="blue")
        k1 = can.create_oval(x + 50, y + 80 - d, x + 50 + d, y + 80,
                             fill="lightgray")
        k2 = can.create_oval(x + 250, y + 80 - d, x + 250 + d, y + 80,
                             fill="lightgray")


def mover():
    dx = 2
    can.move(car1.p1, dx, 0)
    can.move(car1.p2, dx, 0)
    can.move(car1.k1, dx, 0)
    can.move(car1.k2, dx, 0)
    win.after(speed, mover)


win = Tk()
win.title("Моя графическая программа")
can = Canvas(win, width=700, height=350, bg="lightcyan")
speed = 100
car1 = Car()
can.create_rectangle(0, y + 80, 500, y + 80 + 10, fill="darkgray")
can.pack(expand=True, fill=BOTH)
mover()
win.mainloop()
