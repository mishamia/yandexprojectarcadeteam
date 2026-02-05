import arcade
from arcade.gui import UIManager, UILabel, UIFlatButton, UIAnchorLayout, UIBoxLayout, UIInputText

from db_manager import get_db_connection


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

        save_result_button = UIFlatButton(
            text="СОХРАНИТЬ РЕЗУЛЬТАТ",
            width=200,
            height=50,
            size_hint=(None, None)
        )

        save_result_button.center_x = self.window.width / 2
        save_result_button.center_y = self.window.height / 2 - 100

        save_result_button.on_click = self.save_result

        self.manager.add(save_result_button)

    def on_restart_button_click(self, button):
        self.game_view.setup()
        self.window.show_view(self.game_view)

    def save_result(self, event):
        """Показывает диалог ввода имени и сохраняет результат."""
        self.manager.clear()

        # Создаём layout
        anchor = UIAnchorLayout()
        box = UIBoxLayout(vertical=True, space_between=10)

        # Заголовок
        title = UILabel(text="Введите имя:", font_size=20, text_color=arcade.color.WHITE)
        box.add(title)

        # Поле ввода
        input_field = UIInputText(width=200, text="")
        box.add(input_field)

        # Кнопка "Сохранить"
        save_btn = UIFlatButton(text="Сохранить", width=100)
        box.add(save_btn)

        # Обработка нажатия
        def on_save_click(event):
            username = input_field.text.strip()
            if username:
                self._save_to_db(username, self.game_view.level, self.game_view.score)
                # Вернуться в меню или показать сообщение
                self.show_save_success()
            else:
                # Можно показать ошибку: "Имя не может быть пустым"
                pass

        save_btn.on_click = on_save_click

        # Центрируем
        anchor.add(box, anchor_x="center", anchor_y="center")
        self.manager.add(anchor)

        # Перерисовываем
        self.clear()
        self.manager.draw()

    def _save_to_db(self, username: str, level: int, score: int):
        """Сохраняет результат и обновляет статистику пользователя."""
        with get_db_connection() as conn:
            # Убедимся, что пользователь существует
            conn.execute(
                "INSERT OR IGNORE INTO users (username, passings, best_score) VALUES (?, 0, 0)",
                (username,)
            )

            # Получаем текущие значения
            cursor = conn.execute(
                "SELECT id, passings, best_score FROM users WHERE username = ?",
                (username,)
            )
            user = cursor.fetchone()
            user_id = user["id"]
            current_best = user["best_score"]

            # Сохраняем прохождение
            conn.execute(
                "INSERT INTO passings (user_id, level, score) VALUES (?, ?, ?)",
                (user_id, level, score)
            )

            # Обновляем статистику пользователя
            new_passings = user["passings"] + 1
            new_best = max(current_best, score)

            conn.execute(
                "UPDATE users SET passings = ?, best_score = ? WHERE id = ?",
                (new_passings, new_best, user_id)
            )

    def show_save_success(self):
        """Показывает экран успешного сохранения."""
        self.manager.clear()  # Убираем предыдущий GUI

        # Создаём layout
        anchor = UIAnchorLayout()
        box = UIBoxLayout(vertical=True, space_between=20)

        # Заголовок
        success_label = UILabel(
            text="Результат успешно сохранён!",
            font_size=24,
            text_color=arcade.color.WHITE,
            bold=True
        )
        box.add(success_label)

        # Кнопка "В меню"
        menu_button = UIFlatButton(text="В МЕНЮ", width=150, height=40)
        box.add(menu_button)

        # Обработчик нажатия
        def go_to_menu(event):
            from Menus import MenuView
            menu_view = MenuView()
            self.window.show_view(menu_view)

        menu_button.on_click = go_to_menu

        # Центрируем всё
        anchor.add(box, anchor_x="center", anchor_y="center")
        self.manager.add(anchor)

        # Перерисовываем
        self.clear()
        self.manager.draw()

    def on_draw(self):
        self.clear()
        self.manager.draw()
