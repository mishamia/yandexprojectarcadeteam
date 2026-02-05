import arcade
from arcade.gui import UIManager, UIFlatButton
from pyglet.graphics import Batch

from db_manager import get_db_connection


class StatsView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.BLUE_GRAY
        self.manager = UIManager()
        self.players = []
        self.batch = Batch()

    def on_show_view(self):
        self.manager.enable()
        self.load_players()

        # Создаём кнопку "Назад"
        self.manager.clear()
        back_button = UIFlatButton(text="НАЗАД", width=120, height=40)
        back_button.center_x = self.window.width // 2
        back_button.center_y = 50
        back_button.on_click = self.go_to_menu
        self.manager.add(back_button)

    def load_players(self):
        with get_db_connection() as conn:
            cursor = conn.execute("""
                SELECT username, best_score, passings
                FROM users
                ORDER BY best_score DESC, passings DESC
                LIMIT 10
            """)
            self.players = cursor.fetchall()

    def go_to_menu(self, event):
        from Menus import MenuView
        self.window.show_view(MenuView())

    def on_draw(self):
        self.clear()

        arcade.Text(
            "СТАТИСТИКА ИГРОКОВ",
            self.window.width // 2,
            self.window.height - 80,
            arcade.color.GOLD,
            font_size=28,
            anchor_x="center",
            bold=True,
            batch=self.batch
        )

        # Позиции колонок по иксу
        x_place = self.window.width // 2 - 200
        x_name = self.window.width // 2 - 120
        x_score = self.window.width // 2 + 60
        x_passings = self.window.width // 2 + 180

        # Заголовки колонок
        arcade.Text("№", x_place, self.window.height - 120, arcade.color.WHITE, 16, bold=True, batch=self.batch)
        arcade.Text("Игрок", x_name, self.window.height - 120, arcade.color.WHITE, 16, bold=True, batch=self.batch)
        arcade.Text("Счёт", x_score, self.window.height - 120, arcade.color.WHITE, 16, bold=True, batch=self.batch)
        arcade.Text("Прохождений", x_passings, self.window.height - 120, arcade.color.WHITE, 16, bold=True, batch=self.batch)

        # линия таблицы
        arcade.draw_line(
            self.window.width // 2 - 220,
            self.window.height - 130,
            self.window.width // 2 + 220,
            self.window.height - 130,
            arcade.color.GRAY,
            2
        )

        # Данные игроков
        y_start = self.window.height - 160
        for i, player in enumerate(self.players, 1):
            y = y_start - i * 30
            if y < 100:  # не рисуем под кнопкой
                break

            # обрезаем имя до 15 символов
            name = player['username']
            if len(name) > 15:
                name = name[:12] + "..."

            arcade.Text(str(i), x_place, y, arcade.color.LIGHT_GRAY, 14, bold=True, batch=self.batch)
            arcade.Text(name, x_name, y, arcade.color.LIGHT_GRAY, 14, bold=True, batch=self.batch)
            arcade.Text(str(player['best_score']), x_score, y, arcade.color.LIGHT_GRAY, 14, bold=True, batch=self.batch)
            arcade.Text(str(player['passings']), x_passings, y, arcade.color.LIGHT_GRAY, 14, bold=True, batch=self.batch)

        # Рисуем кнопку назад
        self.batch.draw()
        self.manager.draw()
