from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard

import time
screen = Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("Jared's Snake Game")
screen.tracer = 0


snake= Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

def gameOver():
    scoreboard.is_high_score()
    scoreboard.game_over()
    print("game over")
    play_again = screen.textinput(title=f"Game Over score : {scoreboard.score} highest score {scoreboard.highscore}", prompt="Do you want to play again? y/n: ")
    if play_again.lower() == "y" or play_again.lower() == "yes":
        scoreboard.reset()
        snake.reset()
        return True
    else:
        return False


game_is_on = True
quit = True
while quit:
    while game_is_on:
        screen.update()
        time.sleep(0.1)

        snake.move()

        #detect collision with food
        if snake.head.distance(food) < 15: #hit box/ threshold number
            print("nom nom")
            food.refresh()
            snake.extend()
            scoreboard.increase_score()

        #detect collision with wall
        if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() < -290 or snake.head.ycor() < -290:
            game_is_on = gameOver()
            #scoreboard.game_over()

        #detect collision with tail
        for segment in snake.segments[1:]: #the 1 negates the first 2 items in snake.seg
            if snake.head.distance(segment) < 10:
                game_is_on = gameOver()
                #scoreboard.game_over()


screen.exitonclick()