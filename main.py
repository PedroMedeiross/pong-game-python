import time
from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

scoreboard = Scoreboard()
r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()


# CRIAÇÃO DAS PLATAFORMAS
t = Screen()
t.bgcolor("black")
t.setup(width=800, height=600)
t.title("Pong")
# CRIAÇÃO DA TELA


t.listen()
t.onkey(l_paddle.go_up , "Up")
t.onkey(l_paddle.go_dw , "Down")
                                                #MOVIMENTO DAS PLATAFORMAS
t.listen()
t.onkey(r_paddle.go_up , "w")
t.onkey(r_paddle.go_dw , "s")



game_on = True

while game_on:
    t.update()       #UPDATE DA TELA
    time.sleep(0.01)
    ball.move()

    #detectar colisão

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()


    # detectar colisão r_paddle
    if ball.distance(r_paddle) < 45 and ball.xcor() > 320 or ball.distance(l_paddle) < 45 and ball.xcor() < -320:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.reset()
        scoreboard.l_point()

    elif ball.xcor() < -380:
        ball.reset()
        scoreboard.r_point()

    if scoreboard.score_l == 11:
        scoreboard.victory_l()
        ball.hideturtle()
        game_on = False

    elif scoreboard.score_r == 11:
        scoreboard.victory_r()
        ball.hideturtle()
        game_on = False





















t.exitonclick()