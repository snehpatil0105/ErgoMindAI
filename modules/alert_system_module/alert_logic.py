class AlertEngine:

    def generate_alerts(
        self,
        posture,
        fatigue,
        distance,
        ai_mode
    ):

        alerts = []

        # ==========================
        # POSTURE
        # ==========================

        if posture == "Looking Down":

            alerts.append(

                (
                    "Posture Warning",

                    "You are looking down too much"
                )
            )

        elif posture == "Forward Neck":

            alerts.append(

                (
                    "Posture Warning",

                    "Straighten your neck posture"
                )
            )

        # ==========================
        # FATIGUE
        # ==========================

        if fatigue == "Moderate Fatigue":

            alerts.append(

                (
                    "Fatigue Alert",

                    "Mild fatigue detected"
                )
            )

        elif fatigue == "High Fatigue":

            alerts.append(

                (
                    "Fatigue Alert",

                    "Please take a short break"
                )
            )

        # ==========================
        # DISTANCE
        # ==========================

        if distance == "Too Close":

            alerts.append(

                (
                    "Screen Distance",

                    "Move farther from screen"
                )
            )

        elif distance == "Too Far":

            alerts.append(

                (
                    "Screen Distance",

                    "Move closer to screen"
                )
            )

        return alerts