import arcade

# Константы
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
SCREEN_TITLE = "Космический мусорщик"
ROBOT_SPEED = 5
ROBOT_SPEED_BOOST = 10  # скорость при ускорении
ROBOT_SCALE = 0.5


class GameWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.robot_list = None
        self.background_list = None
        self.robot = None
        self.background = None
        self.up_pressed = False
        self.down_pressed = False
        self.left_pressed = False
        self.right_pressed = False
        arcade.set_background_color(arcade.color.BLACK)

    def setup(self):
        self.robot_list = arcade.SpriteList()
        self.background_list = arcade.SpriteList()
        self.background = arcade.Sprite("images/space_sky.png")
        self.background.center_x = SCREEN_WIDTH // 2
        self.background.center_y = SCREEN_HEIGHT // 2
        self.background_list.append(self.background)
        from robot import Robot
        self.robot = Robot()
        self.robot_list.append(self.robot)

    def on_draw(self):
        self.clear()
        self.background_list.draw()
        self.robot_list.draw()
        self.draw_info()

    def draw_info(self):
        speed = ROBOT_SPEED_BOOST if self.robot.is_boosting else ROBOT_SPEED
        arcade.draw_text("Энергия", 10, SCREEN_HEIGHT - 30,
                         arcade.color.WHITE, 14)
        arcade.draw_lrbt_rectangle_filled(10, 2 * self.robot.energy + 10, SCREEN_HEIGHT - 60, SCREEN_HEIGHT - 40,
                                          arcade.color.GREEN)
        arcade.draw_lrbt_rectangle_outline(10, 210, SCREEN_HEIGHT - 60, SCREEN_HEIGHT - 40, arcade.color.WHITE)
        arcade.draw_text("ускорение: Shift", 10, SCREEN_HEIGHT - 90,
                         arcade.color.WHITE, 14)
        arcade.draw_text(f" X: {int(self.robot.center_x)} Y: {int(self.robot.center_y)}",
                         SCREEN_WIDTH - 200, SCREEN_HEIGHT - 30,
                         arcade.color.WHITE, 14)

    def on_update(self, delta_time):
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

        self.robot_list.update()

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

        # Пауза
        elif key == arcade.key.P:
            # будет пауза
            ...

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


def main():
    window = GameWindow()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
