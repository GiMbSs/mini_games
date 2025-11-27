from turtle import Screen
from players import Player1, Player2
from ball import Ball
from score import Score
from field import Field

def game_config():
    screen = Screen()
    screen.setup(width=800, height=600)
    screen.bgcolor('#43822a')
    screen.title('TekBall')
    screen.tracer(0)
    p1 = Player1()
    p2 = Player2()
    b = Ball()
    score = Score()
    f = Field()
    screen.listen()
    screen.onkey(p1.go_up, "w")
    screen.onkey(p1.go_down, "s")
    screen.onkey(p2.go_up, "Up")
    screen.onkey(p2.go_down, "Down")
    return screen, p1, p2, b, score


