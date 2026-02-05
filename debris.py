import arcade
import random

import constants

WORLD_WIDTH = constants.WORLD_WIDTH
WORLD_HEIGHT = constants.WORLD_HEIGHT


class Debris(arcade.Sprite):
    def __init__(self, neighbours_debris_list):
        super().__init__()
        self.type_of_debris = random.randint(0, 2)
        self.texture = arcade.load_texture(f"images/sprites/debris_sprites/debris{self.type_of_debris}.png")
        self.scale = [0.2, 0.3, 0.3][self.type_of_debris]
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

