import arcade
import arcade.gui


class MenuUI:
    def __init__(self, window):
        self.window = window
        self.ui_manager_is_enabled = True
        self.ui_manager = arcade.gui.UIManager()
        self.ui_manager.enable()


        anchor_layout = arcade.gui.UIAnchorLayout()
        self.ui_layout = arcade.gui.UIBoxLayout(align="center",vertical=True, space_between=20)
        self.create_ui_layout()
        anchor_layout.add(self.ui_layout, anchor_x="center", anchor_y="center")
        # TODO: Add options menu layout and functionality
    def create_options_layout(self):
        # Create the options menu layout here
        pass
    def create_ui_layout(self):
        

        resume_button = arcade.gui.UIFlatButton(text="Resume", width=max(200, self.window.width // 8), y=200)
        self.ui_layout.add(resume_button)
        @resume_button.event("on_click")
        def on_click_resume(event):
            self.toggle_gui()

        start_button = arcade.gui.UIFlatButton(text="Start Training", width=max(200, self.window.width // 8), y=0)
        self.ui_layout.add(start_button)

        @start_button.event("on_click")
        def on_click_start(event):
            self.toggle_gui()
            if hasattr(self.window.current_view, 'spawn_ai_cars'):
                self.window.current_view.spawn_ai_cars()

        options_button = arcade.gui.UIFlatButton(text="Options", width=max(200, self.window.width // 8), y=0)
        self.ui_layout.add(options_button)

        @options_button.event("on_click")
        def on_click_options(event):
            self.toggle_gui()

        exit_button = arcade.gui.UIFlatButton(text="Exit", width=max(200, self.window.width // 8), y=0)
        self.ui_layout.add(exit_button)

        @exit_button.event("on_click")
        def on_click_exit(event):
            self.window.close()

        self.ui_manager.add(anchor_layout)
        self.toggle_gui()

    def toggle_gui(self):
        if self.ui_manager_is_enabled:
            self.ui_layout.visible = False
        else:
            self.ui_layout.visible = True
        self.ui_manager_is_enabled = not self.ui_manager_is_enabled

    def enable(self):
        self.ui_manager.enable()
        self.ui_layout.visible = True
        self.ui_manager_is_enabled = True

    def disable(self):
        self.ui_manager.disable()
        self.ui_layout.visible = False
        self.ui_manager_is_enabled = False

    def draw(self):
        if self.ui_manager_is_enabled:
            self.ui_manager.draw()

    def open_options_menu(self):
        # Implement the logic to open the options menu
        pass