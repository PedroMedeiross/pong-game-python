from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.score_l = 0
        self.score_r = 0
        self.update_score()

    def update_score(self):
        self.goto(-100, 200)
        self.write(self.score_l, align="center", font=("Courier", 60, "bold"))
        self.goto(100, 200)
        self.write(self.score_r, align="center", font=("Courier", 60, "bold"))

    def l_point(self):
        self.clear()
        self.score_l += 1
        self.update_score()

    def r_point(self):
        self.score_r += 1
        self.clear()
        self.update_score()

    def victory_l(self):
        self.goto(0, 0)
        self.color("green")
        self.write("VITORIA ESQUERDO", align="center", font=("Courier", 30, "bold"))

    def victory_r(self):
        self.goto(0, 0)
        self.color("green")
        self.write("VITORIA DIREITO", align="center", font=("Courier", 30, "bold"))
