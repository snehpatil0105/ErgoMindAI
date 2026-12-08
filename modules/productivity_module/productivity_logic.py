import time

from app.productivity_storage import (
    ProductivityStorage
)

class ProductivityAnalyzer:

    def __init__(self):

        self.last_check = time.time()

    def analyze_productivity(
        self,
        current_app,
        productivity_state,
        shared_state
    ):

        app = current_app.lower()

        data = ProductivityStorage.load_data()

        productive_apps = data["productive"]

        distracting_apps = data["distracting"]

        current_time = time.time()

        elapsed = (
            current_time -
            self.last_check
        )

        self.last_check = current_time

        # ==========================
        # PRODUCTIVE
        # ==========================

        if any(
            item in app
            for item in productive_apps
        ):
            shared_state.productive_minutes += (
                elapsed / 60
            )
            shared_state.current_category = "Productive"
            productivity_state.productive_time += elapsed

        # ==========================
        # DISTRACTING
        # ==========================

        elif any(
            item in app
            for item in distracting_apps
        ):
            
            shared_state.distracting_minutes += (
                elapsed / 60
            )
            shared_state.current_category = "Distracting"
            productivity_state.distracting_time += elapsed

        else:

            shared_state.neutral_minutes += (
                elapsed / 60
            )
            shared_state.current_category = "Neutral"
            productivity_state.neutral_time += elapsed

        # ==========================
        # APP SWITCHING
        # ==========================

        if (
            productivity_state.last_app and
            productivity_state.last_app != current_app
        ):

            productivity_state.switch_count += 1

        productivity_state.last_app = current_app

        # ==========================
        # PRODUCTIVITY SCORE
        # ==========================

        total_time = (

            productivity_state.productive_time +

            productivity_state.distracting_time + 

            productivity_state.neutral_time
        )

        if total_time > 0:

            score = (

                productivity_state.productive_time /

                total_time
            ) * 100

            score -= min(
                20,
                productivity_state.switch_count * 0.3
            )

            if total_time < 300:

                score *= 0.7

            shared_state.productivity_score = max(
                0,
                round(score)
            )

            shared_state.focus_time = (
                f"{round(productivity_state.productive_time / 60, 1)}m"
            )

        return {

            "productive_time":
            round(
                productivity_state.productive_time / 60,
                1
            ),

            "distracting_time":
            round(
                productivity_state.distracting_time / 60,
                1
            ),

            "switch_count":
            productivity_state.switch_count,

            "score":
            shared_state.productivity_score,

            "category":
            shared_state.current_category
        }