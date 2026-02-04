import arcade

import constants

ENERGY_FOR_COLLECT_BATTERY = constants.ENERGY_FOR_COLLECT_BATTERY

class Battery(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/sprites/battery.png")
        self.scale = 0.75
        self.has_collected = False
        self.energy_for_collect = ENERGY_FOR_COLLECT_BATTERY