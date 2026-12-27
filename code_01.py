from tkinter import *


class Car:

    def __init__(self, x, y, d, dx, dy=0, color="blue"):
        self.run = False
        self.dx = dx
        self.dy = dy
        self.p1 = can.create_polygon((x + 50, y), (x + 100, y - 50),
                                     (x + 200, y - 50), (x + 280, y),
                                     fill="lightblue")
        self.p2 = can.create_rectangle(x, y, x + 350, y + 80 - d // 2,
                                       fill=color)
        self.k1 = can.create_oval(x + 50, y + 80 - d, x + 50 + d, y + 80,
                                  fill="lightgray")
        self.k2 = can.create_oval(x + 250, y + 80 - d, x + 250 + d, y + 80,
                                  fill="lightgray")
        self.fara = can.create_rectangle(x + 330, y + 10, x + 350,
                                         y + 60 - d // 2, fill="yellow")

    def move(self, dx, dy=0):
        can.move(self.p1, dx, dy)
        can.move(self.p2, dx, dy)
        can.move(self.k1, dx, dy)
        can.move(self.k2, dx, dy)
        can.move(self.fara, dx, dy)

    def move_vkey(self, key):
        if key == 87:  # W
            self.move(0, -self.dy)
        if key == 88:  # X
            self.move(0, self.dy)

    def starter(self):
        if not self.run:
            self.run = True
            self.mover()

    def mover(self):
        self.move(self.dx)
        self.move_id = win.after(speed, self.mover)

    def stopper(self):
        if self.run and self.move_id is not None:
            win.after_cancel(self.move_id)
            self.move_id = None
        self.run = False


def key_press(event):
    if event.keycode == 65:  # A
        car1.mover()
    if event.keycode == 68:  # D
        car3.mover()
    if event.keycode == 83:  # S
        car2.starter()
    car2.move_vkey(event.keycode)


def key_release(event):
    if event.keycode == 83:
        car2.stopper()


win = Tk()
win.title("Моя графическая программа")
can = Canvas(win, width=700, height=550, bg="lightcyan")
speed = 100
y = 100
car1 = Car(50, y, 50, 2, color="red")
car2 = Car(50, y + 150, 50, 7, dy=3, color="green")
car3 = Car(50, y + 350, 50, 3)
can.create_rectangle(0, y + 80, 500, y + 80 + 10, fill="darkgray")
can.pack(expand=True, fill=BOTH)
win.bind("<KeyPress>", key_press)
win.bind("<KeyRelease>", key_release)
win.mainloop()
