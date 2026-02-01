import arcade
import random

import constants

SCREEN_WIDTH = constants.SCREEN_WIDTH
SCREEN_HEIGHT = constants.SCREEN_HEIGHT
MIN_ASTEROID_SPEED = constants.MIN_ASTEROID_SPEED
MAX_ASTEROID_SPEED = constants.MAX_ASTEROID_SPEED


class Asteroid(arcade.Sprite):
    def __init__(self):
        super().__init__()
        num_of_texture_asteroid = random.randint(1, 4)
        self.texture = arcade.load_texture(f":resources:images/space_shooter/meteorGrey_big{num_of_texture_asteroid}.png")
        self.scale = random.uniform(0.15, 0.3)
        self.center_x = random.randint(0, SCREEN_WIDTH)
        self.bottom = SCREEN_HEIGHT + random.randint(0, 500)
        # /\/\/\ это чтобы астероиды целым залпом не налетали на игрока а примерно поочереди
        self.speed = random.uniform(MIN_ASTEROID_SPEED, MAX_ASTEROID_SPEED)
        self.change_x = random.uniform(-2, 2)  # смещение траектории по x
        self.change_y = -random.uniform(2, 5)  # скорость полета
        self.direction_rotate = random.choice((-1, 1))
        self.rotation_speed = random.uniform(0.1, 0.75) * self.direction_rotate
        self.has_destroyed = False

    def update(self, delta_time):
        self.center_x += self.change_x * self.speed * delta_time
        self.center_y += self.change_y * self.speed * delta_time
        self.angle += self.rotation_speed
        if self.top < 0:
            self.reset()
        elif (self.top < SCREEN_HEIGHT and (self.right < 0 or self.left > SCREEN_WIDTH)) or self.has_destroyed:
            self.reset()

    def reset(self):
        self.center_x = random.randint(0, SCREEN_WIDTH)
        self.bottom = SCREEN_HEIGHT + random.randint(0, 500)
        self.speed = random.uniform(MIN_ASTEROID_SPEED, MAX_ASTEROID_SPEED)
        self.change_x = random.uniform(-4, 4)
        self.change_y = -random.uniform(2, 5)
        self.direction_rotate = random.choice((-1, 1))
        self.rotation_speed = random.uniform(0.1, 0.75) * self.direction_rotate
        self.has_destroyed = False
