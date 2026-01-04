from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.penup()
        self.hideturtle()
        self.update()


    def update(self):
        self.clear()
        self.goto(-220,260)
        self.write(f"Level: {self.level}", align="center", font=FONT)
        self.level += 1

    def game_over(self):
        self.clear()
        self.goto(0,0)
        self.write(f"GAME OVER", align="center", font=FONT)


