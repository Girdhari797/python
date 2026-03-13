from ursina import *
from ursina.prefabs.health_bar import HealthBar
import menu

app = Ursina()
window.color = color.black

# ---------------- Loading Wheel ----------------
class LoadingWheel(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)

        self.point = Entity(
            parent=self,
            model=Circle(24, mode='point', thickness=.03),
            color=color.light_gray,
            y=.1,
            scale=2
        )

        self.point2 = Entity(
            parent=self,
            model=Circle(12, mode='point', thickness=.03),
            color=color.light_gray,
            y=.1,
            scale=1
        )

        self.text = Text(
            "Loading...",
            parent=self,
            y=-0.15,
            origin=(0,0),
            color=color.white
        )

    def update(self):
        self.point.rotation_z += 4
        self.point2.rotation_z += 2

# ---------------- Title ----------------
title = Text(
    text="Minecraft : Tasks Version\n-- Praneeth Agarwal",
    origin=(0,0),
    scale=2,
    y=0.35,
    color=color.white
)

# ---------------- Loading Screen ----------------
loading_screen = LoadingWheel()

textures_to_load = ['brick','shore','grass','heightmap'] * 50
current_index = 0

# Progress Bar
bar = HealthBar(
    max_value=len(textures_to_load),
    value=0,
    position=(-.5,-.4),
    scale_x=1,
    bar_color=color.gray
)

menu_spawned = False

# ---------------- Update ----------------
def update():
    global current_index, menu_spawned

    if current_index < len(textures_to_load):
        current_index += 1
        bar.value = current_index

    elif not menu_spawned:
        loading_screen.disable()
        bar.disable()
        title.disable()

        menu.show_menu()
        menu_spawned = True

app.run()