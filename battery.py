import arcade


class Battery(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/sprites/battery.png")
        self.scale = 0.75
        self.has_collected = False