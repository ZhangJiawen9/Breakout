from turtle import Turtle
import random


COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STRETCH_WIDTH = 75/20

class BlockManager(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.all_blocks = []
        self.size_frequency = [80, 80, 80, 80, 80, 100, 100, 100, 100, 100, 100, 100, 100]
        self.y_position = [-62.5, 12.5, 87.5, 162.5]

    def create_block(self):
        x = -600
        for i in range(len(self.size_frequency)):
            size = self.random_size()
            for y in self.y_position:
                    new_block = Turtle("square")
                    new_block.penup()
                    new_block.shapesize(stretch_len=size/20, stretch_wid=STRETCH_WIDTH)
                    new_block.color(random.choices(COLORS))
                    new_block.goto(x + (size/2), y)
                    self.all_blocks.append(new_block)
            x += size

    def random_size(self):
        size = random.choice(self.size_frequency)
        self.size_frequency.remove(size)
        return size

    def remove_block(self, block):
        block.hideturtle()
        self.all_blocks.remove(block)
        print(f"Removed block at {block.xcor()}, {block.ycor()}")

    def new_game(self):
        for block in self.all_blocks:
            block.hideturtle()
        self.size_frequency = [80, 80, 80, 80, 80, 100, 100, 100, 100, 100, 100, 100, 100]
        self.all_blocks.clear()
