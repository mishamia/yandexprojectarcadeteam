import arcade
from arcade.gui import UIManager, UILabel, UIFlatButton


class TimeOutView(arcade.View):
    def __init__(self, game_view):
        super().__init__()
        self.background_color = arcade.color.Color(50, 50, 50)
        self.game_view = game_view
        self.manager = UIManager()
        self.manager.enable()

        time_out_label = UILabel(text="ВРЕМЯ ВЫШЛО",
                                 text_color=arcade.color.WHITE,
                                 font_size=30,
                                 font_name="Impact")

        score_endgame_label = UILabel(text=f"Счёт: {self.game_view.score}",
                                      text_color=arcade.color.WHITE,
                                      font_size=20)

        time_out_label.center_x = self.window.width / 2
        time_out_label.center_y = self.window.height / 2 + 100
        self.manager.add(time_out_label)

        score_endgame_label.center_x = self.window.width / 2
        score_endgame_label.center_y = self.window.height / 2 + 50
        self.manager.add(score_endgame_label)

        # Создаём кнопку "перезапусить"
        restart_button = UIFlatButton(
            text="ПЕРЕЗАПУСТИТЬ",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        # Центрируем кнопку по горизонтали и вертикали
        restart_button.center_x = self.window.width / 2
        restart_button.center_y = self.window.height / 2

        # Привязываем обработчик нажатия
        restart_button.on_click = self.on_restart_button_click

        # Добавляем кнопку в менеджер
        self.manager.add(restart_button)

    def on_restart_button_click(self, button):
        self.game_view.setup()
        self.window.show_view(self.game_view)

    def on_draw(self):
        self.clear()
        self.manager.draw()
