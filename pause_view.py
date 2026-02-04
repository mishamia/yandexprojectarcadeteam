import arcade
from arcade.gui import UIManager, UILabel, UIFlatButton

class PauseView(arcade.View):
    def __init__(self, game_view):
        super().__init__()
        self.background_color = arcade.color.BLUE_GRAY
        self.game_view = game_view
        self.manager = UIManager()
        self.manager.enable()

        label = UILabel(text="Пауза",
                        font_size=20,
                        text_color=arcade.color.WHITE,
                        width=300,
                        align="center")
        label.center_x = self.window.width / 2
        label.center_y = self.window.height / 2 + 100
        self.manager.add(label)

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

        to_menu_button = UIFlatButton(
            text="В МЕНЮ",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        to_menu_button.center_x = self.window.width / 2
        to_menu_button.center_y = self.window.height / 2 - 100

        to_menu_button.on_click = self.to_menu

        self.manager.add(to_menu_button)

    def on_restart_button_click(self, button):
        self.game_view.setup()
        self.window.show_view(self.game_view)

    def to_menu(self, event):
        from Menus import MenuView
        self.window.show_view(MenuView())

    def on_draw(self):
        self.clear()
        self.manager.draw()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.game_view)  # Возвращаемся в игру