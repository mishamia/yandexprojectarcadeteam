import arcade
import random

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 390
ASTEROID_SPEED = 20


class Asteroid(arcade.Sprite):
    def __init__(self, scale_asteroid=0.2):
        num_of_texture_asteroid = random.randint(1, 4)
        texture = f":resources:images/space_shooter/meteorGrey_big{num_of_texture_asteroid}.png"
        super().__init__(texture, scale=scale_asteroid)
        self.center_x = random.randint(0, SCREEN_WIDTH)
        self.bottom = SCREEN_HEIGHT + random.randint(0, 500)
        self.speed = random.uniform(1, 3) * ASTEROID_SPEED
        self.change_x = random.uniform(-2, 2)
        self.change_y = -random.uniform(2, 5)

    def update(self, delta_time):
        self.center_x += self.change_x * self.speed * delta_time
        self.center_y += self.change_y * self.speed * delta_time
        if self.top < 0:
            self.reset()
        elif self.top < SCREEN_HEIGHT and (self.right < 0 or self.left > SCREEN_WIDTH):
            self.reset()

    def reset(self):
        self.center_x = random.randint(0, SCREEN_WIDTH)
        self.bottom = SCREEN_HEIGHT + random.randint(0, 500)
        self.speed = random.uniform(1, 3) * ASTEROID_SPEED
        self.change_x = random.uniform(-2, 2)
        self.change_y = -random.uniform(2, 5)
