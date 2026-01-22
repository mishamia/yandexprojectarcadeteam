import arcade
import random

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 390


class Debris(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/debris1.png")
        self.scale = random.uniform(0.015, 0.02)
        self.left = random.randint(0, SCREEN_WIDTH - 50)
        self.bottom = random.randint(0, SCREEN_HEIGHT - 50)
        self.direction_rotate = random.choice((-1, 1))
        self.rotation_speed = random.uniform(0.1, 0.5) * self.direction_rotate

    def update(self, delta_time):
        self.angle += self.rotation_speed