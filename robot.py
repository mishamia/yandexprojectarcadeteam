import arcade

import constants

SCREEN_WIDTH = constants.SCREEN_WIDTH
SCREEN_HEIGHT = constants.SCREEN_HEIGHT
ROBOT_SPEED = constants.ROBOT_SPEED
ROBOT_SPEED_BOOSTED = constants.ROBOT_SPEED_BOOSTED  # скорость при ускорении
ROBOT_SCALE = constants.ROBOT_SCALE


class Robot(arcade.Sprite):
    def __init__(self, robot_scale=0.5):
        super().__init__(":resources:images/space_shooter/playerShip2_orange.png", scale=robot_scale)
        self.health = 3
        self.energy = 100
        self.speed = ROBOT_SPEED
        self.score = 0
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2
        self.change_x = 0
        self.change_y = 0
        self.debris_caring = None
        self.is_boosting = False
        self.defeated = False

        #
        # self.is_accelerating = False
        # self.original_texture = None

    def update(self, delta_time):
        self.center_x += self.change_x * self.speed * delta_time
        self.center_y += self.change_y * self.speed * delta_time

        if self.debris_caring is not None:
            self.debris_caring.center_x = self.center_x
            self.debris_caring.center_y = self.center_y + 50

        if self.is_boosting:
            self.speed = ROBOT_SPEED_BOOSTED
            if self.energy > 0:
                self.energy = self.energy - 0.5
                if self.energy <= 0:
                    self.energy = 0
                    self.is_boosting = False
            else:
                self.is_boosting = False
        else:
            self.speed = ROBOT_SPEED
            if self.energy < 100:
                self.energy = self.energy + 0.1
                #1466

    def freeze(self):
        self.speed = 0
        self.change_x = 0
        self.change_y = 0
        self.defeated = True

    def boom(self):
        self.freeze()
        self.health = 0
        self.energy = 0
        self.score = 0
        self.texture = arcade.load_texture("images/effects/epic_explosion.png")