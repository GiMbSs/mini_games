from turtle import Turtle

class Player1(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("#d6d13e")
        self.shapesize(stretch_wid=6, stretch_len=2)
        self.penup()
        self.goto(-350, 0)

    def go_up(self):
        y = self.ycor()
        if y < 240:
            y += 20
            self.sety(y)

    def go_down(self):
        y = self.ycor()
        if y > -240:
            y -= 20
            self.sety(y)

class Player2(Player1):
    def __init__(self):
        super().__init__()
        self.goto(350, 0)

    def go_up(self):
        y = self.ycor()
        if y < 240:
            y += 20
            self.sety(y)

    def go_down(self):
        y = self.ycor()
        if y > -240:
            y -= 20
            self.sety(y)
