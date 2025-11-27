from turtle import Turtle

class Points(Turtle):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.points = 0
        self.hideturtle()
        self.penup()
        self.goto(-230,150)
        self.config(name)
        
    def config(self,name):
        self.clear()
        self.write(f'Pontuação: {self.points}\nJogador: {name}', align='center', font=('arial',10))

    def increase_points(self):
        self.points += 1
        self.config(self.name)

    def reset(self):
        self.points = 0
        self.clear()
        self.config(self.name)
        
    def hide(self):
        """Esconde o placar"""
        self.clear()
        
    def show(self):
        """Mostra o placar"""
        self.config(self.name)