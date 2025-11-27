from turtle import Turtle
import random

class CarConfig:
    def __init__(self):
        self.cars = []
        self.start_pos = [(0,150),(60,150),(120,150),(-60,150),(-120,150)]
        self.make_car()

    def make_car(self):
        new_car = Turtle()
        colors = ['brown', 'blue', 'yellow', 'cyan', 'green', 'purple']
        new_car.shape('square')
        new_car.shapesize(1.8,3)
        new_car.setheading(270)
        new_car.penup()
        new_car.color(random.choice(colors))
        new_car.goto(random.choice(self.start_pos))
        self.cars.append(new_car)

    def new_cars(self):
        if self.cars[-1].ycor() <= 40:
            self.make_car()

    def move_car(self):
        for car in self.cars:
            car.forward(25)

    def reset(self):
        self.cars = []
        self.make_car()
