import arcade

from Game import GameView

# Константы

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 390
TILE_SCALING = 2
DEAD_ZONE_W = int(SCREEN_WIDTH * 0.35)
DEAD_ZONE_H = int(SCREEN_HEIGHT * 0.45)
CAMERA_LERP = 1.0
SCREEN_TITLE = "Космический мусорщик"


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    game_view = GameView()
    game_view.setup()
    window.show_view(game_view)
    arcade.run()


if __name__ == "__main__":
    main()
