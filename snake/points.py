from turtle import Turtle


class Points(Turtle):
    points_upgrade = 10
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.points = 0
        self.color("#236ca4")
        self.penup()
        self.goto(-215, 260)
        self.write(f"Pontos: {self.points}", align="center", font=("Arial", 15, "normal"))

    def update_points(self):
        self.points += self.points_upgrade
        self.clear()
        self.write(f"Pontos: {self.points}", align="center", font=("Arial", 15, "normal"))

    def reset(self):
        self.points = 0
        self.clear()
        self.write(f"Pontos: {self.points}", align="center", font=("Arial", 15, "normal"))