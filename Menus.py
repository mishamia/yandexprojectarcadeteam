import arcade
from arcade.gui import UIManager, UIFlatButton, UILabel

from Game import GameView
from Stats import StatsView


class MenuView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.BLUE_GRAY

        # Создаём менеджер GUI
        self.manager = UIManager()
        self.manager.enable()

        label = UILabel(text="Главное Меню",
                        font_size=20,
                        text_color=arcade.color.WHITE,
                        width=300,
                        align="center")
        label.center_x = self.window.width / 2
        label.center_y = self.window.height / 2 + 100
        self.manager.add(label)

        # Создаём кнопку "НАЧАТЬ"
        start_button = UIFlatButton(
            text="НАЧАТЬ",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        # Центрируем кнопку по горизонтали и вертикали
        start_button.center_x = self.window.width / 2
        start_button.center_y = self.window.height / 2

        # Привязываем обработчик нажатия
        start_button.on_click = self.on_start_button_click

        # Добавляем кнопку в менеджер
        self.manager.add(start_button)

        stats_button = UIFlatButton(
            text="СТАТИСТИКА",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        stats_button.center_x = self.window.width / 2
        stats_button.center_y = self.window.height / 2 - 50

        stats_button.on_click = self.show_stats

        self.manager.add(stats_button)

    def on_start_button_click(self, event):
        """Обработчик нажатия кнопки."""
        levels_menu_view = levelsMenuView()
        self.window.show_view(levels_menu_view)  # Переключаемся на него

    def show_stats(self, event):
        stats_view = StatsView()
        self.window.show_view(stats_view)

    def on_draw(self):
        self.clear()
        self.manager.draw()

    def on_show_view(self):
        """Включаем обработку событий при показе меню."""
        self.manager.enable()

    def on_hide_view(self):
        """Отключаем при скрытии (опционально, но рекомендуется)."""
        self.manager.disable()


class levelsMenuView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.BLUE_GRAY
        self.manager = UIManager()
        self.manager.enable()

        first_level_button = UIFlatButton(
            text="УРОВЕНЬ 1",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        first_level_button.center_x = self.window.width / 2
        first_level_button.center_y = self.window.height / 2 + 100

        first_level_button.on_click = self.first_level_start

        self.manager.add(first_level_button)

        second_level_button = UIFlatButton(
            text="УРОВЕНЬ 2",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        second_level_button.center_x = self.window.width / 2
        second_level_button.center_y = self.window.height / 2 + 25

        second_level_button.on_click = self.second_level_start

        self.manager.add(second_level_button)

        back_button = UIFlatButton(
            text="НАЗАД",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        back_button.center_x = self.window.width / 2
        back_button.center_y = self.window.height / 2 - 150

        back_button.on_click = self.back

        self.manager.add(back_button)

        third_level_button = UIFlatButton(
            text="УРОВЕНЬ 3",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        third_level_button.center_x = self.window.width / 2
        third_level_button.center_y = self.window.height / 2 - 50

        third_level_button.on_click = self.third_level_start

        self.manager.add(third_level_button)

    def first_level_start(self, event):
        """Обработчик нажатия кнопки."""
        game_view = GameView(1)  # Создаём игровой вид
        game_view.setup()
        self.window.show_view(game_view)  # Переключаемся на него

    def second_level_start(self, event):
        """Обработчик нажатия кнопки."""
        game_view = GameView(2)  # Создаём игровой вид
        game_view.setup()
        self.window.show_view(game_view)  # Переключаемся на него

    def third_level_start(self, event):
        game_view = GameView(3)
        game_view.setup()
        self.window.show_view(game_view)

    def back(self, event):
        menu_view = MenuView()
        self.window.show_view(menu_view)

    def on_draw(self):
        self.clear()
        self.manager.draw()

    def on_show_view(self):
        """Включаем обработку событий при показе меню."""
        self.manager.enable()

    def on_hide_view(self):
        """Отключаем при скрытии (опционально, но рекомендуется)."""
        self.manager.disable()