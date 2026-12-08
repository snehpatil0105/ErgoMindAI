import time

from modules.productivity_module.productivity_tracker import (
    ProductivityTracker
)

from modules.productivity_module.productivity_logic import (
    ProductivityAnalyzer
)

from modules.productivity_module.productivity_state import (
    ProductivityState
)

class ProductivityManager:

    def __init__(self, shared_state):

        self.shared_state = shared_state

        self.monitor = ProductivityTracker()

        self.analyzer = ProductivityAnalyzer()

        self.state = ProductivityState()

        self.last_app = ""

        self.last_update = time.time()

    def update(self):

        current_app = (
            self.monitor.get_active_window()
        )

        if not current_app:
            return

        current_time = time.time()

        elapsed = (
            current_time -
            self.last_update
        )

        self.last_update = current_time

        result = (
            self.analyzer.analyze_productivity(

                current_app,

                self.state,

                self.shared_state
            )
        )

        self.shared_state.productivity_score = (
            result["score"]
        )

        self.shared_state.current_app = (
            current_app
        )

        self.shared_state.current_category = (
            result["category"]
        )