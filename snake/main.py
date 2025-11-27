import time
import turtle
from settings import game_cfg

# Instâncias do jogo
game_instances = None

def main():
    global game_instances
    screen, snake, apple, points = game_cfg()
    game_instances = (screen, snake, apple, points)
    game_on = True
    while game_on:
        time.sleep(0.1)
        snake.move()
        if snake.head.xcor() > 255 or snake.head.xcor() < -255 or snake.head.ycor() > 255 or snake.head.ycor() < -255:
            game_on = False
            turtle.color("#cc0000")
            turtle.goto(0, 0)
            turtle.write("Game Over", align="center", font=("Arial", 24, "normal"))
            turtle.hideturtle()
            turtle.penup() 
            turtle.goto(0, -30)           
            turtle.write("Pressione ESPAÇO para jogar novamente...", align="center", font=("Arial", 16, "normal"))
            turtle.penup()
        if snake.head.distance(apple) < 15:
            apple.refresh()
            snake.extend()
            points.update_points()
        if snake.head_collision():
            game_on = False
            turtle.color("#cc0000")
            turtle.goto(0, 0)
            turtle.write("Game Over", align="center", font=("Arial", 24, "normal"))
            turtle.hideturtle()
            turtle.penup()
            turtle.goto(0, -30)
            turtle.write("Pressione ESPAÇO para jogar novamente...", align="center", font=("Arial", 16, "normal"))
        screen.update()
    screen.onkey(restart_game, "space")
    screen.exitonclick()

def restart_game():
    global game_instances
    if game_instances:
        screen, snake, apple, points = game_instances
        snake.reset()
        apple.reset()
        points.reset()
        screen.clear()
        main()
    else:
        turtle.Screen().clear()
        main()

if __name__ == "__main__":
    main()