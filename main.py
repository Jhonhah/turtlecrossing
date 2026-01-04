import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Set up the screen
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

# Create game objects
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

# listen for user input
screen.listen()
screen.onkey(player.move, "Up")

# control car generation frequency
frequency = 6


# Main game loop
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    # generating car every 6th time loops runs
    if frequency == 6:
        car_manager.gen_car()
        frequency = 0
    car_manager.move_cars()
    frequency += 1

    # Detect collisions with car
    for car in car_manager.cars:
        if player.distance(car) < 20:
            scoreboard.game_over()
            game_is_on = False

    # Detect finish
    if player.finished:
        player.reset_position()
        scoreboard.update()
        car_manager.update_mov_distance()


screen.exitonclick()