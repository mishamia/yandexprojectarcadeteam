import arcade
import random

import constants

SCREEN_WIDTH = constants.SCREEN_WIDTH
SCREEN_HEIGHT = constants.SCREEN_HEIGHT


def set_position(self):
    edge = random.choice(['left', 'right', 'top', 'bottom'])

    if edge == 'left':
        self.center_x = random.randint(20, 50)
        self.center_y = random.randint(50, SCREEN_HEIGHT - 50)
    elif edge == 'right':
        self.center_x = random.randint(SCREEN_WIDTH - 50, SCREEN_WIDTH - 20)
        self.center_y = random.randint(50, SCREEN_HEIGHT - 50)
    elif edge == 'top':
        self.center_x = random.randint(50, SCREEN_WIDTH - 50)
        self.center_y = random.randint(SCREEN_HEIGHT - 50, SCREEN_HEIGHT - 20)
    elif edge == 'bottom':
        self.center_x = random.randint(50, SCREEN_WIDTH - 50)
        self.center_y = random.randint(20, 50)


class Debris(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/sprites/debris1.png")
        self.type = random.randint(0, 2)
        self.scale = [0.02, 0.03, 0.04][self.type]
        self.score_for_collect = [10, 25, 50][self.type]
        self.collect_time = [0.3, 1.0, 1.5][self.type]
        set_position(self)
        self.direction_rotate = random.choice((-1, 1))
        self.rotation_speed = random.uniform(0.1, 0.5) * self.direction_rotate
        self.change_x = 0
        self.change_y = 0
        self.has_collected = False


    def update(self, delta_time):
        self.angle += self.rotation_speed
        # if self.has_collected:
        #     self.alpha = 0
