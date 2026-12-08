from PyQt6.QtWidgets import (

    QFrame,
    QLabel,
    QVBoxLayout
)


class MetricCard(QFrame):

    def __init__(

        self,

        title,

        value,

        status, 
    ):

        super().__init__()

        self.title = title

        self.value = value

        self.status = status

        self.setup_ui()


    def setup_ui(self):

        self.setMinimumHeight(
            180
        )

        self.setStyleSheet(
            """
            QFrame{

                background:white;

                border-radius:20px;

                border:1px solid #E5E7EB;
            }
            """
        )

        layout = QVBoxLayout()

        layout.setContentsMargins(
            25,
            25,
            25,
            25
        )

        layout.setSpacing(12)

        # TITLE
        title_label = QLabel(
            self.title
        )

        title_label.setStyleSheet(
            """
            color:#6B7280;
            font-size:15px;
            background:transparent;
            """
        )

        layout.addWidget(
            title_label
        )

        # VALUE
        self.value_label = QLabel(
            self.value
        )

        self.value_label.setStyleSheet(
            """
            color:#111827;
            font-size:38px;
            font-weight:700;
            background:transparent;
            """
        )

        layout.addWidget(
            self.value_label
        )

        # STATUS
        status_label = QLabel(
            self.status
        )

        status_label.setStyleSheet(
            """
            color:#2563EB;
            font-size:15px;
            font-weight:600;
            background:transparent;
            """
        )

        layout.addWidget(
            status_label
        )

        layout.addStretch()

        self.setLayout(
            layout
        )

    def update_value(self, new_value):
        self.value_label.setText(str(new_value))