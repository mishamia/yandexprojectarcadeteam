import arcade

from Game import GameView

# Константы

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 390
SCREEN_TITLE = "Космический мусорщик"


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    game_view = GameView()
    game_view.setup()
    window.show_view(game_view)
    arcade.run()


if __name__ == "__main__":
    main()
