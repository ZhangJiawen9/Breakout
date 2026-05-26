from turtle import Turtle

FONT = ("Courier", 24, "normal")
ALIGNMENT = "center"


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.level = 1
        self.point = 0
        self.lives = 3
        self.penup()
        self.color("white")
        self.goto(0, 250)
        self.write(f"Level: {self.level} Points: {self.point} Lives: {self.lives}", align=ALIGNMENT, font=FONT)
        self.hideturtle()

    def game_over(self):
        self.goto(0, 0)
        self.write("Game Over", align=ALIGNMENT, font=FONT)

    def next_level(self):
        self.clear()
        self.level += 1
        self.write(f"Level: {self.level} Points: {self.point} Lives: {self.lives}", align=ALIGNMENT, font=FONT)

    def get_points(self):
        self.clear()
        self.point += 10
        self.write(f"Level: {self.level} Points: {self.point} Lives: {self.lives}", align=ALIGNMENT, font=FONT)

    def minus_life(self):
        self.clear()
        self.lives -= 1
        self.write(f"Level: {self.level} Points: {self.point} Lives: {self.lives}", align=ALIGNMENT, font=FONT)

