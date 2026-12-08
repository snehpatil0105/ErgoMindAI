import win32gui


class ActivityTracker:

    def get_active_window(self):

        window = win32gui.GetForegroundWindow()

        title = win32gui.GetWindowText(window)

        return title