from turtle import Turtle

STARTING_POSITION = 0, -250

class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(STARTING_POSITION)
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.color("white")

    def go_right(self):
        new_x = self.xcor() + 20
        self.goto(new_x, self.ycor())

    def go_left(self):
        new_x = self.xcor() - 20
        self.goto(new_x, self.ycor())