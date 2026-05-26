from turtle import Screen
from player import Player
from ball import Ball
from block_manager import BlockManager
from score_board import Scoreboard
import time


screen = Screen()
screen.bgcolor("black")
screen.setup(width=1200, height=600)
screen.title("Breakout")
screen.tracer(0)

platform = Player()
ball = Ball()
block_manager = BlockManager()
score_board = Scoreboard()

screen.listen()
screen.onkey(fun=platform.go_right, key="d")
screen.onkey(fun=platform.go_left, key="a")

block_manager.create_block()
game_is_on = True
while game_is_on:
    screen.update()
    ball.move()
    time.sleep(ball.move_speed)

    # Detect collision with wall
    if ball.xcor() > 580 or ball.xcor() < -580:
        ball.bounce_x()

    # Detect collision with ceiling
    if ball.ycor() > 280:
        ball.bounce_y()

    # Detect collision with platform
    if ball.distance(platform) < 50 and ball.ycor() < -220:
        ball.bounce_y()

    # Detect platform misses
    if ball.ycor() < -280:
        ball.reset_position()
        score_board.minus_life()
        time.sleep(2)

    # Detect collision with block
    for block in block_manager.all_blocks[:]:
        dx = abs(ball.xcor() - block.xcor())
        dy = abs(ball.ycor() - block.ycor())

        if dx < (block.shapesize()[1] * 10) and dy < (block.shapesize()[0] * 10):
            # Determine which side was hit more strongly
            if dx > dy:
                ball.bounce_x()
            else:
                ball.bounce_y()

            block_manager.remove_block(block)
            score_board.get_points()
            break

    # Detect all blocks disappear
    if not block_manager.all_blocks:
        block_manager.new_game()
        block_manager.create_block()
        score_board.next_level()
        ball.reset_position()
        ball.speed_up()

    # Detect no more lives
    if score_board.lives == 0:
        score_board.game_over()
        game_is_on = False



screen.exitonclick()
