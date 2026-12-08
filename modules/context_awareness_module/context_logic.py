class ContextAnalyzer:

    def analyze_context(
        self,
        active_window,
        fatigue_status
    ):

        window = active_window.lower()

        # ==========================
        # MEETING DETECTION
        # ==========================

        if (
            "zoom" in window or
            "meet" in window or
            "teams" in window
        ):

            return (
                "Meeting Mode",
                "Minimal Notifications"
            )

        # ==========================
        # PRODUCTIVITY DETECTION
        # ==========================

        elif (
            "code" in window or
            "pycharm" in window or
            "word" in window
        ):

            return (
                "Focus Mode",
                "Suppress Distractions"
            )

        # ==========================
        # ENTERTAINMENT
        # ==========================

        elif (
            "youtube" in window or
            "netflix" in window
        ):

            return (
                "Entertainment Mode",
                "Reduce Productivity Score"
            )

        # ==========================
        # FATIGUE OVERRIDE
        # ==========================

        elif fatigue_status in [
            "High Fatigue",
            "Extreme Fatigue"
        ]:

            return (
                "Fatigue Risk",
                "Recommend Immediate Break"
            )

        # ==========================
        # DEFAULT
        # ==========================

        return (
            "Normal Work",
            "Standard Monitoring"
        )