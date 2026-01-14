import arcade

ROBOT_SCALE = 0.5
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
ROBOT_SPEED = 5
ROBOT_SPEED_BOOST = 10  # скорость при ускорении
ROBOT_SCALE = 0.5


class Robot(arcade.Sprite):
    def __init__(self, robot_scale=ROBOT_SCALE):
        super().__init__("images/robot.png", scale=robot_scale)
        self.health = 3
        self.energy = 100
        self.score = 0
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2
        self.change_x = 0
        self.change_y = 0
        self.is_boosting = False

        #
        # self.is_accelerating = False
        # self.original_texture = None

    def update(self, delta_time):
        self.center_x += self.change_x * delta_time
        self.center_y += self.change_y * delta_time

        if self.is_boosting:
            if self.energy > 0:
                self.energy = self.energy - 0.5
                if self.energy <= 0:
                    self.energy = 0
                    self.is_boosting = False
            else:
                self.is_boosting = False
        else:
            if self.energy < 100:
                self.energy = self.energy + 0.1
                #1466

        if self.left < 0:
            self.left = 0
        elif self.right > SCREEN_WIDTH:
            self.right = SCREEN_WIDTH
        if self.bottom < 0:
            self.bottom = 0
        elif self.top > SCREEN_HEIGHT:
            self.top = SCREEN_HEIGHT

        # if self.is_accelerating and self.boost_texture:
        #     pass

    def reset(self):
        self.health = 3
        self.energy = 100
        self.score = 0
        self.center_x = 0
        self.center_y = 0