from turtle import Turtle
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("#b2e897")
        self.penup()
        self.move_x = 10
        self.move_y = 10
        self.collision_cooldown = 0

    def move(self):
        new_x = self.xcor() + self.move_x
        new_y = self.ycor() + self.move_y
        self.goto(new_x, new_y)
        
        if self.collision_cooldown > 0:
            self.collision_cooldown -= 1

    def kick_x(self):
        self.move_x *= -1

    def kick_y(self):
        self.move_y *= -1
    
    def kick(self):
        if self.collision_cooldown <= 0:
            self.move_x *= -1
            self.move_y += random.randint(-3, 3)
            if self.move_y > 15:
                self.move_y = 15
            elif self.move_y < -15:
                self.move_y = -15

            self.collision_cooldown = 10

    def reset_position(self):
        self.goto(0, 0)
        self.move_x *= random.choice([-1, 1])
        self.move_y *= random.choice([-1, 1])
        self.collision_cooldown = 0