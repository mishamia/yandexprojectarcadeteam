# все константы

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
TILE_SCALING = 2
WORLD_WIDTH = 1820
WORLD_HEIGHT = 1820

SCREEN_TITLE = "Космический мусорщик"

LEVELS = {
    1: {"time": 120,
        "asteroid_count": 10,
        "debris_count": 5,
        "battery_count": 3,
        "repair_kits_count": 3},
    2: {"time": 90,
        "asteroid_count": 15,
        "debris_count": 10,
        "battery_count": 2,
        "repair_kits_count": 2},
    3: {"time": 60,
        "asteroid_count": 15,
        "debris_count": 15,
        "battery_count": 1,
        "repair_kits_count": 0}
}

DEAD_ZONE_W = int(SCREEN_WIDTH * 0.35)
DEAD_ZONE_H = int(SCREEN_HEIGHT * 0.45)
CAMERA_LERP = 1.0

ROBOT_SPEED = 60
ROBOT_BOOSTED_SPEED_BUFF = 90
ROBOT_SCALE = 0.5
ANIMATION_OF_BOOM_SPEED = 0.1

MIN_ASTEROID_SPEED = 75
MAX_ASTEROID_SPEED = 100

ENERGY_FOR_COLLECT_BATTERY = 50
HEALTH_FOR_COLLECT_REPAIR_KIT = 1