from turtle import Turtle
# go into data.txt and delete everything to set score back to 0
class Scoreboard (Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        #self.highscore = 0
        with open("data.txt", mode="r") as file:
            self.highscore = int(file.read())
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.pendown()
        self.update_scoreboard()
        self.hideturtle()

    def reset(self):
        self.clear()
        self.is_high_score()
        self.color("white")
        self.score = 0
        self.penup()
        self.goto(0, 270)
        self.pendown()
        self.update_scoreboard()

    def is_high_score(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open("data.txt", mode="w") as data:
                data.write(f"{self.highscore}")

    def update_scoreboard(self):
        self.clear()
        self.is_high_score()
        self.write(f"score: {self.score}  High score: {self.highscore}", align="center", font=("Arial", 24, "normal"))

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def game_over(self):
        self.penup()
        self.goto(0,0)
        self.color("dark red")
        self.write("GAME OVER", align="center", font=("Arial", 24, "normal"))