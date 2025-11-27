from turtle import Turtle

class Bg(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.speed("normal")
        self.pensize(3)
        self.penup()
        self.goto(-260, 260)
        self.pendown()
        self.goto(-260, -260)
        self.goto(260, -260)
        self.goto(260, 260)
        self.goto(-260, 260)
