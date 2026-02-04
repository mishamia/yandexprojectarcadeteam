import math

import arcade
import random

import constants

WORLD_WIDTH = constants.WORLD_WIDTH
WORLD_HEIGHT = constants.WORLD_HEIGHT


class Debris(arcade.Sprite):
    def __init__(self, neighbours_debris_list):
        super().__init__()
        self.texture = arcade.load_texture("images/sprites/debris1.png")
        self.type_of_debris = random.randint(0, 2)
        self.scale = [0.02, 0.03, 0.04][self.type_of_debris]
        self.score_for_collect = [10, 25, 50][self.type_of_debris]
        self.collect_time = [0.3, 1.0, 1.5][self.type_of_debris]
        self.neighbours_debris = neighbours_debris_list
        self.direction_rotate = random.choice((-1, 1))
        self.rotation_speed = random.uniform(0.1, 0.5) * self.direction_rotate
        self.change_x = 0
        self.change_y = 0
        self.has_collected = False

    def update(self, delta_time):
        self.angle += self.rotation_speed

    def is_too_close(self, x, y):
        for debris in self.neighbours_debris:
            if debris.has_collected:
                continue
            dx = x - debris.center_x
            dy = y - debris.center_y
            distance = (dx ** 2 + dy ** 2) ** 0.5
            if distance < 50:
                return True
        return False

    def set_position(self):
        x = random.randint(50, WORLD_WIDTH - 50)
        y = random.randint(50, WORLD_HEIGHT - 50)
        while self.is_too_close(x, y):
            x = random.randint(50, WORLD_WIDTH - 50)
            y = random.randint(50, WORLD_HEIGHT - 50)
        self.center_x = x
        self.center_y = y

