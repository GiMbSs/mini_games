from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(0, 250)
        self.color("#074f3b")
        self.score_p1 = 0
        self.score_p2 = 0
        self.write(f"{self.score_p1}   {self.score_p2}", align="center", font=("Arial", 20, "normal"))

    def increase_score_p1(self):
        self.score_p1 += 1
        self.clear()
        self.write(f"{self.score_p1}   {self.score_p2}", align="center", font=("Arial", 20, "normal"))

    def increase_score_p2(self):
        self.score_p2 += 1
        self.clear()
        self.write(f"{self.score_p1}   {self.score_p2}", align="center", font=("Arial", 20, "normal"))
