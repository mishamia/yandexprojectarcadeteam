import arcade
import math
import constants

SCREEN_WIDTH = constants.SCREEN_WIDTH
SCREEN_HEIGHT = constants.SCREEN_HEIGHT
ROBOT_SPEED = constants.ROBOT_SPEED
ROBOT_BOOSTED_SPEED_BUFF = constants.ROBOT_BOOSTED_SPEED_BUFF
ROBOT_SCALE = constants.ROBOT_SCALE
ANIMATION_OF_BOOM_SPEED = constants.ANIMATION_OF_BOOM_SPEED


class Robot(arcade.Sprite):
    def __init__(self, robot_scale=0.5):
        super().__init__()
        self.texture = arcade.load_texture(":resources:images/space_shooter/playerShip2_orange.png")
        self.boom_sound = arcade.load_sound("sounds/epic_explosion.mp3")
        self.scale = robot_scale
        self.health = 1
        self.energy = 100
        self.speed = ROBOT_SPEED
        self.speed_buff = 0
        self.score = 0
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2
        self.change_x = 0
        self.change_y = 0
        self.angle = -90
        self.debris_caring = None
        self.space_hold_start = None
        self.is_boosting = False
        self.defeated = False

    def update(self, delta_time):
        if self.is_boosting:
            self.speed_buff = ROBOT_BOOSTED_SPEED_BUFF
            if self.energy > 0:
                self.energy -= 0.5
                if self.energy <= 0:
                    self.energy = 0
                    self.is_boosting = False
            else:
                self.is_boosting = False
        else:
            self.speed_buff = 0
            if self.energy < 100:
                self.energy += 0.1

        if self.change_x != 0 or self.change_y != 0:
            angle_radians = math.atan2(self.change_x, self.change_y)
            angle_degrees = math.degrees(angle_radians)
            self.angle = angle_degrees

        if self.debris_caring is not None:
            offset = 30
            angle_rad = math.radians(self.angle)
            front_x = self.center_x + offset * math.sin(angle_rad)
            front_y = self.center_y + offset * math.cos(angle_rad)
            self.debris_caring.center_x = front_x
            self.debris_caring.center_y = front_y
            self.speed_buff -= self.debris_caring.type_of_debris * 20

        self.speed = ROBOT_SPEED + self.speed_buff
        self.center_x += self.change_x * self.speed * delta_time
        self.center_y += self.change_y * self.speed * delta_time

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
        arcade.play_sound(self.boom_sound)
        self.texture = arcade.load_texture("images/effects/epic_explosion.png")
