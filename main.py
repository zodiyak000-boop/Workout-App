from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from datetime import datetime

class WorkoutApp(App):
    def build(self):
        self.title = "Calisthenics Tracker"
        self.workout_log = []

        # Layout Principal
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        # Title
        title_label = Label(
            text="🏆 MY WORKOUT TRACKER", 
            font_size='24sp', 
            bold=True, 
            size_hint_y=None, 
            height=50
        )
        main_layout.add_widget(title_label)

        # Dropdown / Spinner
        self.exercise_spinner = Spinner(
            text='Select Exercise',
            values=('Front Lever Progression', 'Muscle-Up Tech', 'Handstand Push-Ups', 'Weighted Pull-ups'),
            size_hint_y=None,
            height=50
        )
        main_layout.add_widget(self.exercise_spinner)

        # Inputs Horizontal
        inputs_layout = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=50)
        
        self.sets_input = TextInput(hint_text="Sets", input_filter='int', multiline=False)
        self.reps_input = TextInput(hint_text="Reps / Secs", input_filter='int', multiline=False)
        
        inputs_layout.add_widget(self.sets_input)
        inputs_layout.add_widget(self.reps_input)
        main_layout.add_widget(inputs_layout)

        # Log Button
        log_button = Button(
            text="LOG WORKOUT 🔥", 
            background_color=(1, 0.5, 0, 1), 
            size_hint_y=None, 
            height=50
        )
        log_button.bind(on_press=self.log_workout)
        main_layout.add_widget(log_button)

        # Status
        self.status_label = Label(text="No workouts logged yet.", size_hint_y=None, height=100)
        main_layout.add_widget(self.status_label)

        # Save Button
        save_button = Button(text="Save & Quit", size_hint_y=None, height=50)
        save_button.bind(on_press=self.save_and_quit)
        main_layout.add_widget(save_button)

        return main_layout

    def log_workout(self, instance):
        if self.exercise_spinner.text != 'Select Exercise' and self.sets_input.text and self.reps_input.text:
            log_entry = {
                "exercise": self.exercise_spinner.text,
                "sets": self.sets_input.text,
                "reps": self.reps_input.text
            }
            self.workout_log.append(log_entry)
            self.status_label.text = f"Logged: {log_entry['exercise']} ({log_entry['sets']}x{log_entry['reps']})"
            self.sets_input.text = ""
            self.reps_input.text = ""

    def save_and_quit(self, instance):
        if self.workout_log:
            with open("gui_history.txt", "a") as file:
                current_date = datetime.now().strftime("%Y-%m-%d %H:%M")
                file.write(f"📅 GUI SESSION: {current_date}\n")
                for log in self.workout_log:
                    file.write(f" - {log['exercise']}: {log['sets']} Sets x {log['reps']} Reps\n")
                file.write("\n")
        self.stop()

if __name__ == '__main__':
    WorkoutApp().run()

