import arcade
from pyglet.graphics import Batch

from Debris import Debris
from robot import Robot
from Asteroid import Asteroid

# Константы

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 390
SCREEN_TITLE = "Космический мусорщик"
ASTEROID_COUNT = 15
TIME = 60
DEBRIS_COUNT = 5


class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.texture_background = arcade.load_texture("images/space_sky.png")

    def setup(self):
        self.robot_list = arcade.SpriteList()
        self.robot = Robot()
        self.robot_list.append(self.robot)
        self.asteroids_list = arcade.SpriteList()
        for _ in range(ASTEROID_COUNT):
            asteroid = Asteroid()
            self.asteroids_list.append(asteroid)
        self.game_state = "PLAYING"
        self.score = 0
        self.total_time = TIME

        self.debris_list = arcade.SpriteList()
        for _ in range(DEBRIS_COUNT):
            debris = Debris()
            self.debris_list.append(debris)

        self.batch = Batch()

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rect(self.texture_background,
                                 arcade.rect.XYWH(self.width // 2, self.height // 2, self.width, self.height))
        self.asteroids_list.draw()
        self.debris_list.draw()
        self.robot_list.draw()
        self.draw_info()
        if self.game_state == "GAME_OVER":
            self.draw_defeat()
        if self.game_state == "END":
            self.draw_end()

    def draw_info(self):
        energy_text = arcade.Text("Энергия", 10, self.height - 30,
                                  arcade.color.WHITE, 14, batch=self.batch)
        arcade.draw_lrbt_rectangle_filled(10, self.robot.energy + 10, self.height - 60, self.height - 40,
                                          arcade.color.GREEN)
        arcade.draw_lrbt_rectangle_outline(10, 110, self.height - 60, self.height - 40, arcade.color.WHITE)

        health_text = arcade.Text("a" * self.robot.health, self.width - 120, self.height - 60, arcade.color.WHITE, 20,
                                  batch=self.batch)
        score_text = arcade.Text(f"Счёт: {self.score}", self.width - 90, 20, arcade.color.WHITE, 20, batch=self.batch)

        minutes = int(self.total_time) // 60
        seconds = int(self.total_time) % 60
        time_text = arcade.Text(f"{minutes:02d}:{seconds:02d}", self.width / 2 - 30, self.height - 60,
                                arcade.color.WHITE, 28, batch=self.batch)
        self.batch.draw()

    def on_update(self, delta_time):
        if self.game_state == "PLAYING":
            if self.robot.health <= 0:
                self.game_state = "GAME_OVER"

            self.asteroids_list.update()
            self.robot_list.update()
            if self.total_time > 0:
                self.total_time -= delta_time
            else:
                self.total_time = 0
                self.game_state = "END"

            for asteroid in self.asteroids_list:
                if arcade.check_for_collision(self.robot, asteroid):
                    asteroid.has_destroyed = True
                    self.robot.health -= 1 if self.robot.health > 0 else 0

        self.debris_list.update()
        for debris in self.debris_list:
            if not debris.has_collected and arcade.check_for_collision(self.robot, debris):
                debris.has_collected = True
        self.robot_list.update()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP:
            self.robot.change_y = 1
        elif key == arcade.key.DOWN:
            self.robot.change_y = -1
        elif key == arcade.key.LEFT:
            self.robot.change_x = -1
        elif key == arcade.key.RIGHT:
            self.robot.change_x = 1
        if key == arcade.key.LSHIFT or key == arcade.key.RSHIFT:
            self.robot.is_boosting = True

    def on_key_release(self, key, modifiers):
        if key == arcade.key.UP or key == arcade.key.DOWN:
            self.robot.change_y = 0
        if key == arcade.key.LEFT or key == arcade.key.RIGHT:
            self.robot.change_x = 0
        if key == arcade.key.LSHIFT or key == arcade.key.RSHIFT:
            self.robot.is_boosting = False

        if key == arcade.key.R:
            self.setup()

    def draw_defeat(self):
        arcade.draw_lrbt_rectangle_filled(
            0,
            self.width,
            0,
            self.height,
            (0, 0, 0, 180))
        defeat_text = arcade.Text("ВЫ ПРОИГРАЛИ", 110, self.height // 2, arcade.color.WHITE, 44, font_name="Impact",
                                  batch=self.batch)
        restart_text = arcade.Text("Жмите R для рестарта", 160, self.height // 2 - 50, arcade.color.WHITE, 20,
                                   batch=self.batch)
        self.batch.draw()

    def draw_end(self):
        arcade.draw_lrbt_rectangle_filled(
            0,
            self.width,
            0,
            self.height,
            (0, 0, 0, 180))
        time_out_text = arcade.Text("ВРЕМЯ ВЫШЛО", 190, self.height // 2 + 100, arcade.color.WHITE, 30,
                                    font_name="Impact", batch=self.batch)
        score_endgame_text = arcade.Text(f"Счёт: {self.score}", 255, self.height // 2 + 60, arcade.color.WHITE, 20,
                                         batch=self.batch)
        restart_text = arcade.Text("Жмите R для рестарта", 190, self.height // 2 - 130, arcade.color.WHITE, 20,
                                   batch=self.batch)
        self.batch.draw()


def main():
    window = GameWindow(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
