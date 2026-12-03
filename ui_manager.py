import arcade
import arcade.gui

class MenuUI:
    def __init__(self, window):
        self.window = window
        self.ui_manager_is_enabled = True
        self.ui_manager = arcade.gui.UIManager()
        self.ui_manager.enable()


        self.anchor_layout = arcade.gui.UIAnchorLayout()
        self.ui_layout = arcade.gui.UIBoxLayout(align="center",vertical=True, space_between=20)
        self.create_ui_layout()
        self.ui_options_layout = arcade.gui.UIBoxLayout(align="center", vertical=True, space_between=20, width=max(800, self.window.width // 2), height=max(400, self.window.height // 2), size_hint=(.8,.8))
        self.ui_options_layout.with_background(color=arcade.color.DARK_SLATE_GRAY).with_border(color=arcade.color.WHITE, width=2)
        self.create_options_layout()
        self.anchor_layout.add(self.ui_layout, anchor_x="center", anchor_y="center")

    def create_options_layout(self):
        back_button = arcade.gui.UIFlatButton(text="Back", width=max(200, self.window.width // 8), y=0)
        self.ui_options_layout.add(back_button)

        @back_button.event("on_click")
        def on_click_back(event):

            self.anchor_layout.remove(self.ui_options_layout)
            self.anchor_layout.add(self.ui_layout, anchor_x="center", anchor_y="center")

        row_1 = arcade.gui.UIBoxLayout(align="left", vertical=False, space_between=20)
        row_1.add(arcade.gui.UILabel(text="Number of Cars: ", width=max(200, self.window.width // 8), height=40))
        ui_slider = arcade.gui.UISlider(value=30, min_value=1, max_value=100, width=max(200, self.window.width // 8), height=40)
        row_1.add(ui_slider)
        @ui_slider.event("on_change")
        def on_change_slider(event):
            self.num_cars_label.text = str(int(ui_slider.value))
            if hasattr(self.window.current_view, 'num_cars'):
                self.window.current_view.num_cars = int(ui_slider.value)
            
        self.num_cars_label = arcade.gui.UILabel(text="30", width=max(200, self.window.width // 8), height=40)
        row_1.add(self.num_cars_label)

        self.file_input = arcade.gui.UIInputText(text="best_movements.json", width=max(200, self.window.width // 8), height=4)
        row_1.add(self.file_input)

        self.ui_options_layout.add(row_1)


        # Add more options widgets here as needed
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
            self.anchor_layout.remove(self.ui_layout)
            self.anchor_layout.add(self.ui_options_layout, anchor_x="center", anchor_y="center")

        exit_button = arcade.gui.UIFlatButton(text="Exit", width=max(200, self.window.width // 8), y=0)
        self.ui_layout.add(exit_button)

        @exit_button.event("on_click")
        def on_click_exit(event):
            self.window.close()

        save_movements = arcade.gui.UIFlatButton(text="Save Best Movements", width=max(200, self.window.width // 8), y=0)
        self.ui_layout.add(save_movements)

        @save_movements.event("on_click")
        def on_click_save(event):
              if hasattr(self.window.current_view, 'ai_cars'):
                self.window.current_view.ai_cars.save_best_movements(self.file_input.text)

        load_movements = arcade.gui.UIFlatButton(text="Load Best Movements", width=max(200, self.window.width // 8), y=0)
        self.ui_layout.add(load_movements)

        @load_movements.event("on_click")
        def on_click_load(event):
             if hasattr(self.window.current_view, 'ai_cars'):
                self.window.current_view.ai_cars.load_best_movements(self.file_input.text)

        self.ui_manager.add(self.anchor_layout)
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

    