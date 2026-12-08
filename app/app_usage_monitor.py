import time
import win32gui


class AppUsageMonitor:

    def __init__(self):

        self.current_app = ""

        self.start_time = time.time()

        self.usage_data = {}

    def get_active_app(self):

        window = win32gui.GetForegroundWindow()

        title = win32gui.GetWindowText(window)

        return title

    def update_usage(self):

        active_app = self.get_active_app()

        current_time = time.time()

        elapsed = (
            current_time -
            self.start_time
        )

        if self.current_app:

            if (
                self.current_app
                not in self.usage_data
            ):

                self.usage_data[
                    self.current_app
                ] = 0

            self.usage_data[
                self.current_app
            ] += elapsed

        self.current_app = active_app

        self.start_time = current_time

    def get_usage_data(self):

        return self.usage_data