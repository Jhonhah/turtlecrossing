from turtle import Turtle
from random import randint, choice
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.color(choice(COLORS))
        self.penup()
        self.setheading(180)
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=2)

class CarManager:
    def __init__(self):
        self.level = 1
        self.y_pos = []
        self.cars = []
        self.gen_y_pos()
        self.move_distance = STARTING_MOVE_DISTANCE


    def gen_y_pos(self):
        for i in range(-250,260,15):
            self.y_pos.append(i)

    def gen_car(self):
        car = Car()
        car.goto(320,choice(self.y_pos))
        self.cars.append(car)

    def update_mov_distance(self):
        self.move_distance += MOVE_INCREMENT

    def move_car(self):
        for car in self.cars:
            car.fd(self.move_distance)
            if car.xcor() < -320:
                self.cars.remove(car)
