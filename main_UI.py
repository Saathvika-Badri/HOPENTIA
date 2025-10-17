import threading
import time
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
import database
import location_services
import telegram_alerts

class HopentiaApp(App):
    def build(self):
        #  Set background color: Light Purple
        Window.clearcolor = (0.9, 0.8, 1, 1)  

        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)

        #  Title Label: Dark Purple Text
        self.title_label = Label(text="HOPENTIA", font_size=50, bold=True, color=(0.3, 0, 0.5, 1))
        layout.add_widget(self.title_label)

        button_color = (0.5, 0, 0.5, 1)  # Dark Purple
        font_size = 25  # Set font size for buttons and text input

        #  Manual Input: Dark Purple Background with Bright White Text
        self.loc_name_input = TextInput(
            hint_text="Enter Location Name:",
            multiline=False,
            background_color=(0.5, 0, 0.5, 1),  # Dark Purple Background
            foreground_color=(1, 1, 1, 1),  # Bright White Text
            cursor_color=(1, 1, 1, 1),  # Bright White Cursor
            hint_text_color=(1, 1, 1, 1),  # Bright White Hint Text
            font_size=font_size
        )
        layout.add_widget(self.loc_name_input)

        #  Buttons with dark purple background and larger text
        self.save_button = Button(text=" Save Location", background_color=button_color, font_size=font_size, on_press=self.save_location)
        layout.add_widget(self.save_button)

        self.show_last_button = Button(text=" Show Last Location", background_color=button_color, font_size=font_size, on_press=self.show_last_location)
        layout.add_widget(self.show_last_button)

        self.show_all_button = Button(text=" Show All Locations", background_color=button_color, font_size=font_size, on_press=self.show_all_locations)
        layout.add_widget(self.show_all_button)

        self.lost_alert_button = Button(text=" Lost Alert", background_color=button_color, font_size=font_size, on_press=self.lost_alert)
        layout.add_widget(self.lost_alert_button)

        self.monitor_safety_button = Button(text=" Monitor Safety Zones", background_color=button_color, font_size=font_size, on_press=self.monitor_safety_zones)
        layout.add_widget(self.monitor_safety_button)

        #  Scrollable view for displaying locations
        self.scroll_view = ScrollView(size_hint=(1, None), size=(400, 200))
        self.all_locations_layout = GridLayout(cols=1, size_hint_y=None)
        self.scroll_view.add_widget(self.all_locations_layout)
        layout.add_widget(self.scroll_view)

        #  Start location monitoring in the background
        threading.Thread(target=self.monitor_location, daemon=True).start()

        return layout

    #  Save a location with only the location name
    def save_location(self, instance):
        loc_name = self.loc_name_input.text.strip()
        if loc_name:
            database.save_location(loc_name)
            self.loc_name_input.text = ""

    #  Show the last stored location
    def show_last_location(self, instance):
        last_loc = database.get_last_location()
        self.title_label.text = f"Last Location: {last_loc}"

    #  Show all saved locations with dark purple text
    def show_all_locations(self, instance):
        locations = database.get_all_locations()
        self.all_locations_layout.clear_widgets()
        for loc in locations:
            self.all_locations_layout.add_widget(Label(text=loc, size_hint_y=None, height=30, color=(0.3, 0, 0.5, 1)))  # Dark purple text
        self.all_locations_layout.height = len(locations) * 30

    #  Send a lost alert via Telegram
    def lost_alert(self, instance):
        telegram_alerts.send_telegram_alert(" Alert! Patient is lost!")

    #  Check if the current location is in a safety zone
    def monitor_safety_zones(self, instance):
        current_location = location_services.get_current_location()

        if not current_location:
            print("[DEBUG] No location received!")
            return  

        current_location = current_location.strip().lower()
        print(f"[DEBUG] Checking location: {current_location}")

        safety_zones = [zone.lower() for zone in database.get_all_safety_zones()]

        if current_location not in safety_zones:
            telegram_alerts.send_telegram_alert(f" Alert! Patient has stepped out of the safety zone: {current_location}")
        else:
            print(f"[DEBUG] Patient is SAFE at {current_location}")

    #  Monitor continuously if the patient is outside the safety zone
    def monitor_location(self):
        while True:
            current_location = location_services.get_current_location()

            if not current_location:
                print("[DEBUG] No location received!")
                time.sleep(5)
                continue  

            current_location = current_location.strip().lower()
            print(f"[DEBUG] Monitoring Location: {current_location}")

            safety_zones = [zone.lower() for zone in database.get_all_safety_zones()]

            if current_location not in safety_zones:
                telegram_alerts.send_telegram_alert(f" Alert! Patient has left the safety zone: {current_location}")
            else:
                print(f"[DEBUG] Patient is SAFE at {current_location}")

            time.sleep(60) 

if __name__ == "__main__":
    HopentiaApp().run()
