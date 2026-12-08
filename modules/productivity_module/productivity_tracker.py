import win32gui


class ProductivityTracker:

    def get_active_window(self):

        window = win32gui.GetForegroundWindow()

        title = win32gui.GetWindowText(window)

        if not title:

            return "Unknown App"

        return title