import turtle
from road import Road
from player import Player
from car import CarConfig
from points import Points


def game_config():
    screen = turtle.Screen()
    screen.setup(600,600)
    screen.title('Turtle Save')
    screen.tracer(0)
    screen.bgcolor('beige')
    player_name = screen.textinput('Jogador', 'Digite seu nome:')
    screen.update()
    road = Road()
    player = Player()
    car = CarConfig()
    points = Points(player_name)
    screen.listen()
    screen.onkey(player.move_right,'Right')
    screen.onkey(player.move_left,'Left')

    return screen, car, player, points, road
