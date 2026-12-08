import sys
import threading

from PyQt6.QtWidgets import QApplication

from auth.login_window import LoginWindow

from core.shared_state import SharedState

from core.central_hub import CentralHub


# ==========================
# CREATE APPLICATION
# ==========================

app = QApplication(sys.argv)

# ==========================
# CREATE ONE SHARED STATE
# ==========================

shared_state = SharedState()

# ==========================
# START CENTRAL HUB
# ==========================

central_hub = CentralHub(shared_state)

hub_thread = threading.Thread(

    target=central_hub.run,

    daemon=True
)

hub_thread.start()

# ==========================
# OPEN LOGIN WINDOW
# ==========================

window = LoginWindow(shared_state)

window.show()

# ==========================
# START APP
# ==========================

sys.exit(app.exec())