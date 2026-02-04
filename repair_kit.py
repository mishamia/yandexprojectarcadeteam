import arcade

import constants

HEALTH_FOR_COLLECT_REPAIR_KIT = constants.HEALTH_FOR_COLLECT_REPAIR_KIT


class RepairKit(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/sprites/repair_kit.png")
        self.scale = 0.75
        self.has_collected = False
        self.health_for_collect = HEALTH_FOR_COLLECT_REPAIR_KIT
