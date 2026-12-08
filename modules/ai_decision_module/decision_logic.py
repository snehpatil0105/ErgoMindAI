class AIDecisionEngine:

    def make_decision(
        self,
        fatigue,
        eye_condition,
        posture,
        context,
        distance
    ):

        # ==========================
        # FATIGUE
        # ==========================

        if fatigue in [
            "High",

            "High Fatigue",

            "Extreme Fatigue"
        ]:

            return (

                "HIGH",

                "Take Break",

                "Health Protection"
            )

        # ==========================
        # POSTURE
        # ==========================

        if posture in [

            "Forward Neck",

            "Looking Down"
        ]:

            return (

                "MEDIUM",

                "Correct Posture",

                "Posture Correction"
            )

        # ==========================
        # DISTANCE
        # ==========================

        if distance == "Too Close":

            return (

                "MEDIUM",

                "Adjust Distance",

                "Eye Protection"
            )

        # ==========================
        # DEFAULT
        # ==========================

        return (

            "LOW",

            "Continue Work",

            "Deep Focus"
        )