# Game window
# Loop

from turtle import Turtle, Screen
from scoreboard import Scoreboard
from snake import Snake
from food import Food

import time

import snake
window = Screen()
window.setup(width=800, height=400)
window.bgcolor("white") 
window.title("Snake Game")
window.tracer(0)



sam = Snake()
food = Food()
score = Scoreboard()


game_is_on = True
while game_is_on:

    sam.move()
    window.update()
    time.sleep(0.1)
    window.listen()
    window.onkey(sam.up, "Up")
    window.onkey(sam.down, "Down")
    window.onkey(sam.left, "Left")  
    window.onkey(sam.right, "Right")

    if sam.head.distance(food) < 15:

        food.appear()
        sam.extend()
        score.increase_score()

    if sam.head.xcor() > 370 or sam.head.xcor() < -370 or sam.head.ycor() > 170 or sam.head.ycor() < -170:
        game_is_on = False
        score.game_over()


    for segment in sam.turtles[:-1]:
        if sam.head.distance(segment) < 10:
            game_is_on = False
            score.game_over()
        



window.exitonclick()