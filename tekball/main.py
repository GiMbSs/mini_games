import time
from settings import game_config

game_instances = None

def main():
    global game_instances
    screen, p1, p2, b, score = game_config()
    while True:
        time.sleep(0.1)
        if b.xcor() > 360 or b.xcor() < -360:
            b.kick_x()
        if b.ycor() > 260 or b.ycor() < -260:
            b.kick_y()
        if b.distance(p1) < 45 or b.distance(p2) < 45:
            b.kick()
        if b.xcor() > 365:
            score.increase_score_p1()
            b.reset_position()
        elif b.xcor() < -365:
            score.increase_score_p2()
            b.reset_position()
        b.move()
        screen.update()

if __name__ == "__main__":
    main()

