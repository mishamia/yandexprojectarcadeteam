import arcade
from robot import Robot
from Asteroid import Asteroid

# Константы

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 390
SCREEN_TITLE = "Космический мусорщик"
ASTEROID_COUNT = 6
ROBOT_SPEED = 1
ROBOT_SPEED_BOOST = 2  # скорость при ускорении
ROBOT_SCALE = 0.5


class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.texture_background = arcade.load_texture("images/space_sky.png")

    def setup(self):
        self.robot_list = arcade.SpriteList()
        self.robot = Robot()
        self.robot_list.append(self.robot)
        self.up_pressed = False
        self.down_pressed = False
        self.left_pressed = False
        self.right_pressed = False
        self.game_state = "PLAYING"
        self.asteroids_list = arcade.SpriteList()
        for _ in range(ASTEROID_COUNT):
            asteroid = Asteroid()
            self.asteroids_list.append(asteroid)

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rect(self.texture_background,
                                 arcade.rect.XYWH(self.width // 2, self.height // 2, self.width, self.height))
        self.asteroids_list.draw()
        self.robot_list.draw()
        self.draw_info()
        if self.game_state == "GAME_OVER":
            self.draw_defeat()

    def draw_info(self):
        speed = ROBOT_SPEED_BOOST if self.robot.is_boosting else ROBOT_SPEED
        arcade.draw_text("Энергия", 10, SCREEN_HEIGHT - 30,
                         arcade.color.WHITE, 14)
        arcade.draw_lrbt_rectangle_filled(10, self.robot.energy + 10, SCREEN_HEIGHT - 60, SCREEN_HEIGHT - 40,
                                          arcade.color.GREEN)
        arcade.draw_lrbt_rectangle_outline(10, 110, SCREEN_HEIGHT - 60, SCREEN_HEIGHT - 40, arcade.color.WHITE)
        arcade.draw_text(f" X: {int(self.robot.center_x)} Y: {int(self.robot.center_y)}",
                         SCREEN_WIDTH - 200, SCREEN_HEIGHT - 30,
                         arcade.color.WHITE, 14)
        arcade.draw_text("❤️" * self.robot.health, SCREEN_WIDTH - 120, SCREEN_HEIGHT - 60, arcade.color.WHITE, 20)

    def on_update(self, delta_time):
        if self.game_state == "PLAYING":
            if self.robot.health <= 0:
                self.game_state = "GAME_OVER"

            self.asteroids_list.update()

            for asteroid in self.asteroids_list:
                if arcade.check_for_collision(self.robot, asteroid):
                    asteroid.has_destroyed = True
                    self.robot.health -= 1 if self.robot.health > 0 else 0

            self.robot_list.update()
            current_speed = ROBOT_SPEED_BOOST if self.robot.is_boosting else ROBOT_SPEED
            dx, dy = 0, 0
            if self.up_pressed and not self.down_pressed:
                dy = current_speed
            elif self.down_pressed and not self.up_pressed:
                dy = -current_speed
            if self.left_pressed and not self.right_pressed:
                dx = -current_speed
            elif self.right_pressed and not self.left_pressed:
                dx = current_speed
            if dx != 0 and dy != 0:
                dx *= 0.7071  # 1/√2
                dy *= 0.7071
            # Обновление позиции робота !!!
            self.robot.center_x += dx
            self.robot.center_y += dy

        # self.robot.is_accelerating = self.shift_pressed
        if self.robot.left < 0:
            self.robot.left = 0
        elif self.robot.right > SCREEN_WIDTH:
            self.robot.right = SCREEN_WIDTH

        if self.robot.bottom < 0:
            self.robot.bottom = 0
        elif self.robot.top > SCREEN_HEIGHT:
            self.robot.top = SCREEN_HEIGHT

    def on_key_press(self, key, modifiers):
        # Движение
        if key in (arcade.key.UP, arcade.key.W):
            self.up_pressed = True
        elif key in (arcade.key.DOWN, arcade.key.S):
            self.down_pressed = True
        elif key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = True
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = True

        # Ускорение
        elif key == arcade.key.LSHIFT or key == arcade.key.RSHIFT:
            self.robot.is_boosting = True

    def on_key_release(self, key, modifiers):
        if key in (arcade.key.UP, arcade.key.W):
            self.up_pressed = False
        elif key in (arcade.key.DOWN, arcade.key.S):
            self.down_pressed = False
        elif key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = False
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = False
        elif key == arcade.key.LSHIFT or key == arcade.key.RSHIFT:
            self.robot.is_boosting = False

        if key == arcade.key.R:
            self.setup()

    def draw_defeat(self):
        arcade.draw_lrbt_rectangle_filled(
            0,
            SCREEN_WIDTH,
            0,
            SCREEN_HEIGHT,
            (0, 0, 0, 180))
        arcade.draw_text("ВЫ ПРОИГРАЛИ", 110, self.height // 2, arcade.color.WHITE, 44, font_name="Impact")
        arcade.draw_text("Жмите R для рестарта", 160, self.height // 2 - 50, arcade.color.WHITE, 20)


def main():
    window = GameWindow(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
