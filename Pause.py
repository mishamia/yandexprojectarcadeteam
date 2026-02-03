import arcade
from pyglet.graphics import Batch


class PauseView(arcade.View):
    def __init__(self, game_view):
        super().__init__()
        self.background_color = arcade.color.BLUE_GRAY
        self.game_view = game_view  # Сохраняем, чтобы вернуться
        self.batch = Batch()
        self.pause_text = arcade.Text("Пауза", self.window.width / 2, self.window.height / 2,
                                      arcade.color.WHITE, font_size=40, anchor_x="center", batch=self.batch)

    def on_draw(self):
        self.clear()
        self.batch.draw()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.game_view)  # Возвращаемся в игру