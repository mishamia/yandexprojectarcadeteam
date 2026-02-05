import arcade
import random

ANIMATION_SPEED = 0.1


class Explosion(arcade.Sprite):
    def __init__(self, x, y):
        super().__init__(scale=2)
        self.textures = []
        for i in range(16):
            texture = arcade.load_texture(f"images/effects/epic_explosion_frames/frame_{i:03d}.png")
            self.textures.append(texture)
        self.texture = self.textures[0]

        self.center_x, self.center_y = x, y
        self.animation_frame = 0
        self.is_active = True
        self.animation_timer = 0
        self.scale = 0.5

    def update(self, delta_time: float = 1 / 60):
        if self.is_active:
            self.animation_timer += delta_time
            if self.animation_timer > ANIMATION_SPEED:
                self.animation_timer = 0
                self.animation_frame += 1
                if self.animation_frame >= len(self.textures):
                    self.is_active = False
                    self.remove_from_sprite_lists()
                else:
                    self.texture = self.textures[self.animation_frame]
