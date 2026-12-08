import json
import os
from pathlib import Path


class ProductivityStorage:

    FILE_PATH = (
        Path(__file__).resolve().parent.parent
        / "productive_apps.json"
    )

    DEFAULT_DATA = {

        "productive": [

            "code",
            "visual studio",
            "pycharm",
            "jupyter",
            "word",
            "excel",
            "figma",
            "canva"
        ],

        "distracting": [

            "youtube",
            "instagram",
            "discord",
            "netflix",
            "steam"
        ]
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