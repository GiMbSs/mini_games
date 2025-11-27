import time
import turtle

from settings import game_config

game_instances = None

def main():
    global game_instances
    screen, car, player, points, road = game_config()
    game_instances = (screen, car, player, points, road)
    game_on = True
    while game_on:
        if len(car.cars) > 6:
            del car.cars[0]
        for unit_car in car.cars:
            if abs(unit_car.ycor() - player.ycor()) < 30 and abs(unit_car.xcor() - player.xcor()) < 40:
                points.hide()  # Esconder o placar
                turtle.clear()
                turtle.color('#cc0000')
                turtle.penup()
                turtle.write('GAME OVER', align='center', font=('arial',25,'bold'))
                turtle.hideturtle()
                turtle.goto(0, -30)
                turtle.write('Pressione ESPAÇO para jogar novamente', align='center', font=('arial',15,'normal'))
                game_on = False
            if unit_car.ycor() == -200:
                points.increase_points()
        time.sleep(0.1)
        car.move_car()
        screen.update()
        car.new_cars()
        if player.xcor() > 150 or player.xcor() < -150:
            points.hide()  # Esconder o placar
            turtle.clear()
            turtle.color('#cc0000')
            turtle.penup()
            turtle.write('GAME OVER', align='center', font=('arial',25,'bold'))
            turtle.hideturtle()
            turtle.goto(0, -30)
            turtle.write('Pressione ESPAÇO para jogar novamente', align='center', font=('arial',15,'normal'))
            game_on = False
    screen.listen()
    screen.onkey(restart_game, 'space')
    screen.exitonclick()

def restart_game():
    global game_instances
    if game_instances:
        screen, car, player, points, road = game_instances
        points.reset()
        player.reset()
        car.reset()
        road.reset()
        screen.clear()
        main()
    else:
        turtle.Screen().clear()
        main()

if __name__ == '__main__':
    main()






