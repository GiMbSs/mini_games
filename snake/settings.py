import turtle

from bg import Bg
from snake_cfg import Snake
from apple import Apple
from points import Points

def game_cfg():
    screen = turtle.Screen()
    screen.setup(width=600, height=600)
    screen.title("Jogo da cobrinha")
    screen.bgcolor("beige")
    bg = Bg()
    points = Points()
    snake = Snake() 
    apple = Apple()
    screen.tracer(0)
    screen.listen()
    screen.onkey(snake.right_move, "Right")
    screen.onkey(snake.left_move, "Left")
    screen.onkey(snake.up_move, "Up")
    screen.onkey(snake.down_move, "Down")

    return screen, snake, apple, points
