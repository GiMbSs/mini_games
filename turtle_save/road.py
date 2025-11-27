from turtle import Turtle

class Road(Turtle):
    def __init__(self):
        super().__init__()
        #right limit
        self.pensize(4)
        self.penup()
        self.goto(150,-400)
        self.pendown()
        self.goto(150,400)

        #dotted lines
        self.pensize(3)
        #2line
        self.write_line((90,-400))
        self.write_line((-90,-400))
        #3line
        self.write_line((30,-400))
        self.write_line((-30,-400))

        #left limit
        self.pensize(4)
        self.penup()
        self.goto(-150,-400)
        self.pendown()
        self.goto(-150,400)



    def write_line(self, pos):
        self.setheading(90)
        self.penup()
        self.goto(pos)
        for line in range(30):
            self.forward(20)
            self.penup()
            self.forward(20)
            self.pendown()
    
    def reset(self):
        self.clear()
        self.hideturtle()
