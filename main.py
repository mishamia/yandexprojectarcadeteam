import arcade

from Game import GameWindow, SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE

def main():
    window = GameWindow(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()