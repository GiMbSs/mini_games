from turtle import Turtle

class Field(Turtle):
    def __init__(self):
        super().__init__()
        self.draw_field()

    def draw_field(self):
        self.penup()
        self.color("white")
        self.pensize(3)
        self.goto(-370, -280)
        self.pendown()
        self.goto(370, -280)
        self.goto(370, 280)
        self.goto(-370, 280)
        self.goto(-370, -280)
        self.penup()
        self.goto(0, 280)
        self.pendown()
        self.goto(0, -280)
        self.penup()
        self.goto(0, -100)
        self.pendown()
        self.circle(100)
        self.penup()
        self.goto(0, 0)
        self.pendown()
        self.dot(20)
        self.penup()

