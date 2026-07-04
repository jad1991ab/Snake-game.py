from turtle import Turtle
import random

class Food(Turtle):    
    def __init__(self):
        super().__init__("circle")
        self.color("green")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.appear()
        
    def appear(self):
        x = random.randint(-380, 380)
        y = random.randint(-180, 180)
        self.goto(x, y)