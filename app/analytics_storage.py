import json
import os
from pathlib import Path


class AnalyticsStorage:

    FILE_PATH = (
        Path(__file__).resolve().parent.parent
        / "analytics_data.json"
    )

    DEFAULT_DATA = {

        "productivity_history": [],

         "total_screen_seconds": 0,

        "weekly_usage": [
            0, 0, 0, 0, 0, 0, 0
        ],

        "alert_settings": {

            "close_screen_alert_time": 5,

            "fatigue_alert_time": 60,

            "posture_alert_time": 20,

            "mobile_alert_time": 15,

            "break_reminder_time": 1800,

            "alert_type": "Popup"
        }
    }

    @classmethod
    def load_data(cls):

        if not os.path.exists(cls.FILE_PATH):

            cls.save_data(
                cls.DEFAULT_DATA
            )

        with open(
            cls.FILE_PATH,
            "r"
        ) as file:

            return json.load(file)

    @classmethod
    def save_data(cls, data):

        with open(
            cls.FILE_PATH,
            "w"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )