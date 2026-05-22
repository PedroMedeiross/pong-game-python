from turtle import Turtle, Screen

class Paddle(Turtle):

    def __init__(self , position):
        super().__init__()
        self.shape("square")
        self.color("white")                                                #CRIÇÃO DE UMA PLATAFORMA
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)



    def go_up(self):
        self.sety(self.ycor() + 20)        #MOVIMENTO DAS PLATAFORMAS PARA CIMA


    def go_dw(self):
        self.sety(self.ycor() - 20)        #MOVIMENTO DAS PLATAFORMAS PARA BAIXO
