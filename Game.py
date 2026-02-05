import random

import arcade
from boom_sprite import Explosion
from pyglet.graphics import Batch

import boom_sprite
import constants
from debris import Debris
from defeat_view import DefeatView
from repair_kit import RepairKit
from robot import Robot
from asteroid import Asteroid
from battery import Battery
from pause_view import PauseView
from time_out_view import TimeOutView

# Константы

WORLD_WIDTH = constants.WORLD_WIDTH
WORLD_HEIGHT = constants.WORLD_HEIGHT
TILE_SCALING = constants.TILE_SCALING
DEAD_ZONE_W = constants.DEAD_ZONE_W
DEAD_ZONE_H = constants.DEAD_ZONE_H
CAMERA_LERP = constants.CAMERA_LERP


def is_too_close(x, y, dist_need_away, away_from):
    for debris in away_from:
        if debris.has_collected:
            continue
        dx = x - debris.center_x
        dy = y - debris.center_y
        distance = (dx ** 2 + dy ** 2) ** 0.5
        if distance < dist_need_away:
            return True
    return False


def set_position_sprite(self, sprite, away_from, dist_need_away=100):
    x = random.randint(300, WORLD_WIDTH - 300)
    y = random.randint(300, WORLD_HEIGHT - 300)
    while (is_too_close(x, y, dist_need_away, away_from)
           or arcade.check_for_collision_with_list(sprite, self.recycling_base_list)):
        x = random.randint(300, WORLD_WIDTH - 300)
        y = random.randint(300, WORLD_HEIGHT - 300)
    sprite.center_x = x
    sprite.center_y = y

def draw_heart(x, y, size=10, color=arcade.color.RED):
    """Рисует сердечко"""
    arcade.draw_circle_filled(x - size // 2, y + size // 2, size // 2, color)
    arcade.draw_circle_filled(x + size // 2, y + size // 2, size // 2, color)
    points = [
        (x - size, y + size // 2),
        (x + size, y + size // 2),
        (x, y - size // 2)
    ]
    arcade.draw_polygon_filled(points, color)


class GameView(arcade.View):
    def __init__(self, level):
        super().__init__()
        self.level = level

        self.time = constants.LEVELS[level]["time"]
        self.asteroid_count = constants.LEVELS[level]["asteroid_count"]
        self.debris_count = constants.LEVELS[level]["debris_count"]
        self.battery_count = constants.LEVELS[level]["battery_count"]
        self.repair_kits_count = constants.LEVELS[level]["repair_kits_count"]

        self.texture_background = arcade.load_texture("images/backgrounds/stars.png")

    def setup(self):
        self.world_camera = arcade.camera.Camera2D()
        self.gui_camera = arcade.camera.Camera2D()

        self.tile_map = arcade.load_tilemap("tile_map/spaceshooter2_tile_map.tmx", scaling=TILE_SCALING)
        self.collisions_list = self.tile_map.sprite_lists['collisions']
        self.collisions_list.append(self.tile_map.sprite_lists['collisions2'][0])

        self.recycling_base_list = arcade.SpriteList()
        self.recycling_base = arcade.Sprite()
        self.recycling_base.texture = arcade.load_texture(
            "assets/PNG/Sprites/Station/spaceStation_032.png",
            hit_box_algorithm=arcade.hitbox.algo_detailed)
        self.recycling_base.center_x = 1381
        self.recycling_base.center_y = 172
        self.recycling_base_list.append(self.recycling_base)

        self.recycling_bucket_list = arcade.SpriteList()
        self.recycling_bucket = arcade.Sprite(scale=1.5)
        self.recycling_bucket.texture = arcade.load_texture(
            "assets/PNG/Sprites/Station/spaceStation_007.png").rotate_90()
        self.recycling_bucket.center_x = self.recycling_base.center_x - 42
        self.recycling_bucket.center_y = self.recycling_base.top - 30
        self.recycling_bucket_list.append(self.recycling_bucket)

        self.robot_list = arcade.SpriteList()
        self.robot = Robot()
        self.robot.center_x = self.recycling_base.left
        self.robot.center_y = self.recycling_base.center_y
        self.robot_list.append(self.robot)

        self.explosion_list = arcade.SpriteList()

        self.world_width = int(self.tile_map.width * self.tile_map.tile_width * TILE_SCALING)
        self.world_height = int(self.tile_map.height * self.tile_map.tile_height * TILE_SCALING)
        self.physics_engine = arcade.PhysicsEngineSimple(self.robot, (self.collisions_list, self.recycling_base_list))

        self.asteroids_list = arcade.SpriteList()
        for _ in range(self.asteroid_count):
            asteroid = Asteroid()
            self.asteroids_list.append(asteroid)

        self.debris_list = arcade.SpriteList()
        for _ in range(self.debris_count):
            debris = Debris(self.debris_list)
            set_position_sprite(self, sprite=debris, away_from=self.debris_list)
            self.debris_list.append(debris)
        self.recycled_debris_list = arcade.SpriteList()

        self.game_state = "PLAYING"
        self.score = 0
        self.total_time = self.time
        self.defeat_timer = None

        self.batterys_list = arcade.SpriteList()
        for _ in range(self.battery_count):
            battery = Battery()
            set_position_sprite(self, sprite=battery, away_from=self.batterys_list)
            self.batterys_list.append(battery)

        self.repair_kits_list = arcade.SpriteList()
        for _ in range(self.repair_kits_count):
            repair_kit = RepairKit()
            set_position_sprite(self, sprite=repair_kit, away_from=self.repair_kits_list)
            self.repair_kits_list.append(repair_kit)

        self.batch = Batch()

    def on_draw(self):
        self.clear()

        self.world_camera.use()
        arcade.draw_texture_rect(
            self.texture_background,
            arcade.rect.XYWH(
                self.world_width // 2,
                self.world_height // 2,
                self.world_width,
                self.world_height
            )
        )
        self.asteroids_list.draw()
        self.debris_list.draw()
        self.recycling_base_list.draw()
        self.robot_list.draw()
        self.batterys_list.draw()
        self.repair_kits_list.draw()
        self.recycling_bucket_list.draw()
        self.explosion_list.draw()

        self.gui_camera.use()

        self.draw_info()

    def draw_info(self):
        energy_x = 10
        energy_y = self.height - 60
        energy_width = 100
        energy_height = 20

        arcade.draw_lrbt_rectangle_outline(
            energy_x,
            energy_x + energy_width,
            energy_y,
            energy_y + energy_height,
            arcade.color.WHITE
        )
        filled_width = energy_width * (self.robot.energy / 100)
        arcade.draw_lrbt_rectangle_filled(
            energy_x,
            energy_x + filled_width,
            energy_y,
            energy_y + energy_height,
            arcade.color.GREEN
        )

        energy_text = arcade.Text(
            "Энергия",
            energy_x,
            energy_y + energy_height + 5,
            arcade.color.WHITE,
            14,
            batch=self.batch
        )

        heart_x = self.width - 120
        heart_y = self.window.height - 60
        for i in range(3):
            if i < (3 - self.robot.health):
                color = arcade.color.GRAY
            else:
                color = arcade.color.RED
            draw_heart(heart_x + i * 25, heart_y, size=12, color=color)

        score_text = arcade.Text(
            f"Счёт: {self.score}",
            self.width - 20,
            20,
            arcade.color.WHITE,
            20,
            anchor_x="right",
            anchor_y="bottom",
            batch=self.batch
        )

        minutes = int(self.total_time) // 60
        seconds = int(self.total_time) % 60
        time_text = arcade.Text(
            f"{minutes:02d}:{seconds:02d}",
            self.width / 2 - 30,
            self.height - 60,
            arcade.color.WHITE,
            28,
            batch=self.batch
        )

        if self.robot.space_hold_start is not None and self.robot.debris_caring is None:
            for debris in self.debris_list:
                if arcade.check_for_collision(self.robot, debris):
                    hold_duration = self.robot.space_hold_start - self.total_time
                    progress = min(hold_duration / debris.collect_time, 1.0)

                    bar_x = self.width // 2 - 100
                    bar_y = 40
                    bar_width = 200
                    bar_height = 10
                    bar_right = bar_x + bar_width * progress

                    arcade.draw_lrbt_rectangle_outline(
                        bar_x, bar_x + bar_width, bar_y, bar_y + bar_height,
                        arcade.color.WHITE
                    )
                    arcade.draw_lrbt_rectangle_filled(
                        bar_x, bar_right, bar_y, bar_y + bar_height,
                        arcade.color.GREEN
                    )
                    break

        self.batch.draw()

    def on_update(self, delta_time):
        self.explosion_list.update()

        if self.total_time > 0:
            self.total_time -= delta_time
        else:
            self.total_time = 0
            if self.game_state == "PLAYING":
                self.game_state = "END"
                self.do_time_out()
                return

        if self.game_state == "DEFEAT":
            if self.defeat_timer is None:
                self.defeat_timer = self.total_time

            time_since_defeat = self.total_time - self.defeat_timer
            if time_since_defeat <= -2.0:
                self.do_defeat()
                self.defeat_timer = None
            return

        if self.game_state != "PLAYING":
            return

        self.asteroids_list.update()
        self.debris_list.update()
        self.robot_list.update()
        self.physics_engine.update()

        for asteroid in self.asteroids_list:
            if arcade.check_for_collision(self.robot, asteroid):
                asteroid.has_destroyed = True
                if self.robot.health > 0:
                    self.robot.health -= 1
                    if self.robot.health <= 0:
                        self.robot.boom()
                        explosion = Explosion(self.robot.center_x + 30, self.robot.center_y)
                        self.explosion_list.append(explosion)
                        self.game_state = "DEFEAT"
                        self.defeat_timer = None
                break

        if (self.robot.space_hold_start is not None
                and self.robot.debris_caring is None):
            in_collision = False
            for debris in self.debris_list:
                if arcade.check_for_collision(self.robot, debris):
                    in_collision = True
                    hold_duration = self.robot.space_hold_start - self.total_time
                    if hold_duration >= debris.collect_time:
                        self.robot.debris_caring = debris
                        debris.has_collected = True
                        self.robot.space_hold_start = None
                    break
            if not in_collision:
                self.robot.space_hold_start = None

        for debris in self.debris_list:
            if (not debris.has_collected
                    and arcade.check_for_collision(debris, self.recycling_bucket)):
                self.score += debris.score_for_collect
                self.recycled_debris_list.append(debris)
                self.debris_list.remove(debris)
                break

        for battery in self.batterys_list:
            if (not battery.has_collected
                    and arcade.check_for_collision(battery, self.robot)):
                self.robot.energy = min(self.robot.energy + battery.energy_for_collect, 100)
                self.batterys_list.remove(battery)
                break

        for repair_kit in self.repair_kits_list:
            if (not repair_kit.has_collected
                    and arcade.check_for_collision(repair_kit, self.robot)):
                self.robot.health = min(self.robot.health + repair_kit.health_for_collect, 3)
                self.repair_kits_list.remove(repair_kit)
                break

        self.debris_list.update()
        self.physics_engine.update()
        self.robot_list.update()

        self.world_camera.position = arcade.math.lerp_2d(
            self.world_camera.position,
            self.robot.position,
            CAMERA_LERP,
        )
        cam_x, cam_y = self.world_camera.position
        dz_left = cam_x - DEAD_ZONE_W // 2
        dz_right = cam_x + DEAD_ZONE_W // 2
        dz_bottom = cam_y - DEAD_ZONE_H // 2
        dz_top = cam_y + DEAD_ZONE_H // 2

        px, py = self.robot.center_x, self.robot.center_y
        target_x, target_y = cam_x, cam_y

        if px < dz_left:
            target_x = px + DEAD_ZONE_W // 2
        elif px > dz_right:
            target_x = px - DEAD_ZONE_W // 2
        if py < dz_bottom:
            target_y = py + DEAD_ZONE_H // 2
        elif py > dz_top:
            target_y = py - DEAD_ZONE_H // 2

        half_w = self.world_camera.viewport_width / 2
        half_h = self.world_camera.viewport_height / 2
        right_bound = 120
        top_bound = 120
        target_x = max(half_w, min(self.world_width - half_w - right_bound, target_x))
        target_y = max(half_h, min(self.world_height - half_h - top_bound, target_y))

        smooth_x = (1 - CAMERA_LERP) * cam_x + CAMERA_LERP * target_x
        smooth_y = (1 - CAMERA_LERP) * cam_y + CAMERA_LERP * target_y
        self.world_camera.position = (smooth_x, smooth_y)

    def on_key_press(self, key, modifiers):
        if self.robot.defeated:
            return
        if key in (arcade.key.UP, arcade.key.W):
            self.robot.change_y = 1
        elif key in (arcade.key.DOWN, arcade.key.S):
            self.robot.change_y = -1
        elif key in (arcade.key.LEFT, arcade.key.A):
            self.robot.change_x = -1
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.robot.change_x = 1
        if key in (arcade.key.LSHIFT, arcade.key.RSHIFT):
            self.robot.is_boosting = True
        if key == arcade.key.SPACE and self.robot.debris_caring is None:
            for debris in self.debris_list:
                if arcade.check_for_collision(self.robot, debris):
                    self.robot.space_hold_start = self.total_time
                    break
        if key == arcade.key.Q:
            if self.robot.debris_caring:
                self.robot.debris_caring.has_collected = False
                self.robot.debris_caring = None
        if key == arcade.key.ESCAPE:
            pause_view = PauseView(self)
            self.window.show_view(pause_view)

    def on_key_release(self, key, modifiers):
        if self.robot.defeated:
            return
        if key in (arcade.key.UP, arcade.key.DOWN, arcade.key.W, arcade.key.S):
            self.robot.change_y = 0
        if key in (arcade.key.LEFT, arcade.key.RIGHT, arcade.key.A, arcade.key.D):
            self.robot.change_x = 0
        if key in (arcade.key.LSHIFT, arcade.key.RSHIFT):
            self.robot.is_boosting = False
        if key == arcade.key.SPACE:
            self.robot.space_hold_start = None

    def do_defeat(self):
        defeat_view1 = DefeatView(self)
        self.window.show_view(defeat_view1)

    def do_time_out(self):
        self.robot.freeze()
        time_out_view1 = TimeOutView(self)
        self.window.show_view(time_out_view1)
