from turtle import Turtle

class Snake:
    start_pos = [(0,0), (20,0)]
    speed = 13
    right = 0
    up = 90
    down = 270
    left = 180

    def __init__(self):
        self.body = []
        self.init_snake()
        self.head = self.body[0]

    def init_snake(self):
        for pos in self.start_pos:
            self.create_snake(pos)

    def create_snake(self, pos, color='#0cbc0c'):
        snake = Turtle(shape="square")
        snake.color(color)
        snake.penup()
        snake.goto(pos)
        self.body.append(snake)

    def right_move(self):
        if self.head.heading() != self.left:
            self.head.setheading(self.right)
    
    def left_move(self):
        if self.head.heading() != self.right:
            self.head.setheading(self.left)

    def up_move(self):
        if self.head.heading() != self.down:
            self.head.setheading(self.up)
    
    def down_move(self):
        if self.head.heading() != self.up:
            self.head.setheading(self.down)

    def move(self):
        for i in range(len(self.body) - 1, 0, -1):
            self.body[i].goto(self.body[i - 1].xcor(), self.body[i - 1].ycor())
        self.head.forward(self.speed)

    def extend(self):
        self.create_snake(self.body[-1].pos(), '#006400')

    def head_collision(self):
        for segment in self.body[1:]:
            if self.head.distance(segment) < 5:
                return True
    
    def reset(self):
        self.body = []
        self.init_snake()
        self.head = self.body[0]