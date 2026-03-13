from ursina import *
import level1

class MenuMenu(Entity):
    """Main Menu Class"""

    def __init__(self):
        super().__init__(parent=camera.ui)

        # Main menu, options, help
        self.main_menu = Entity(parent=self, enabled=True)
        self.options_menu = Entity(parent=self, enabled=False)
        self.help_menu = Entity(parent=self, enabled=False)

        # Background
        self.background = Sprite('shore', color=color.dark_gray, z=1)

        # Main menu title
        Text("MAIN MENU", parent=self.main_menu, y=0.4, origin=(0,0), color=color.white)

        # Switch between menus
        def switch(menu_to_enable, menu_to_disable):
            menu_to_enable.enable()
            menu_to_disable.disable()

        # Start game button
        def start_game():
            destroy(self)        # remove menu
            level1.start_level() # launch level 1

        # Buttons in main menu
        ButtonList(
            button_dict={
                "Start": Func(start_game),
                "Options": Func(lambda: switch(self.options_menu, self.main_menu)),
                "Help": Func(lambda: switch(self.help_menu, self.main_menu)),
                "Exit": Func(application.quit)
            },
            y=0,
            parent=self.main_menu
        )

        # OPTIONS MENU
        Text("OPTIONS MENU", parent=self.options_menu, y=0.4, origin=(0,0), color=color.white)
        Button(
            text="Back",
            parent=self.options_menu,
            y=-0.3,
            scale=(0.1,0.05),
            color=rgb(50,50,50),
            on_click=lambda: switch(self.main_menu, self.options_menu)
        )

        # HELP MENU
        Text("HELP MENU", parent=self.help_menu, y=0.4, origin=(0,0), color=color.white)
        ButtonList(
            button_dict={
                "Gameplay": Func(print_on_screen,"Gameplay Help"),
                "Battle": Func(print_on_screen,"Battle Help"),
                "Control": Func(print_on_screen,"Control Help"),
                "Back": Func(lambda: switch(self.main_menu, self.help_menu))
            },
            y=0,
            parent=self.help_menu
        )

    def input(self, key):
        """Keyboard input"""
        if self.main_menu.enabled and key == "escape":
            application.quit()
        elif self.options_menu.enabled and key == "escape":
            self.main_menu.enable()
            self.options_menu.disable()
        elif self.help_menu.enabled and key == "escape":
            self.main_menu.enable()
            self.help_menu.disable()

# Function called from main.py to spawn menu
def show_menu():
    return MenuMenu()
