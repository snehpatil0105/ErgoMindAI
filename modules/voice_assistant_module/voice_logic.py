import random


class VoiceAssistantLogic:

    def generate_voice_message(
        self,
        posture,
        fatigue,
        distance,
        ai_mode
    ):

        messages = []

        # ==========================
        # POSTURE
        # ==========================

        if posture == "Looking Down":

            messages.append(
                "You are looking down too much."
            )

        elif posture == "Forward Neck":

            messages.append(
                "Please straighten your neck posture."
            )

        # ==========================
        # FATIGUE
        # ==========================

        if fatigue == "Moderate Fatigue":

            messages.append(
                "You are starting to feel tired."
            )

        elif fatigue == "High Fatigue":

            messages.append(
                "High fatigue detected. "
                "Please take a break."
            )

        elif fatigue == "Extreme Fatigue":

            messages.append(
                "Extreme fatigue detected."
            )

        # ==========================
        # DISTANCE
        # ==========================

        if distance == "Too Close":

            messages.append(
                "Please move farther from the screen."
            )

        elif distance == "Too Far":

            messages.append(
                "You are sitting too far away."
            )

        # ==========================
        # AI MODES
        # ==========================

        if ai_mode == "Health Protection":

            messages.append(
                "Health protection mode active."
            )

        elif ai_mode == "Deep Focus":

            messages.append(
                "Deep focus mode enabled."
            )

        # ==========================
        # RANDOM MESSAGE
        # ==========================

        if messages:

            return random.choice(messages)

        return None