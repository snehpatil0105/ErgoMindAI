import time


class FatigueAnalyzer:

    def __init__(self):

        # BLINK DATA
        self.blink_count = 0

        self.eye_closed_frames = 0

        self.last_blink_time = time.time()

        self.fatigue_level = "Low Fatigue"

    # ==========================
    # BLINK UPDATE
    # ==========================

    def update_blink(
        self,
        eye_ratio
    ):

        blink_detected = False

        # EYE CLOSED
        if eye_ratio < 0.16:

            self.eye_closed_frames += 1

        else:

            # BLINK CONFIRMED
            if self.eye_closed_frames > 2:

                self.blink_count += 1

                blink_detected = True

            self.eye_closed_frames = 0

        return blink_detected

    # ==========================
    # BLINK RATE
    # ==========================

    def calculate_blink_rate(self):

        elapsed_minutes = (

            time.time() -

            self.last_blink_time
        ) / 60

        if elapsed_minutes <= 0:

            return 0

        blink_rate = (

            self.blink_count /

            elapsed_minutes
        )

        return round(blink_rate, 2)

    # ==========================
    # FATIGUE LEVEL
    # ==========================

    def calculate_fatigue_level(
        self,
        eye_ratio,
        ergonomic_score,
        attention_score
    ):

        fatigue_score = 0

        # EYE FATIGUE
        if eye_ratio < 0.16:

            fatigue_score += 45

        elif eye_ratio < 0.22:

            fatigue_score += 20

        # ERGONOMIC PENALTY
        fatigue_score += (
            100 - ergonomic_score
        ) * 0.3

        # ATTENTION PENALTY
        fatigue_score += (
            100 - attention_score
        ) * 0.2

        # ANALYSIS
        if fatigue_score < 30:

            status = "Low Fatigue"

        elif fatigue_score < 60:

            status = "Moderate Fatigue"

        else:

            status = "High Fatigue"

        self.fatigue_level = status

        return (
            round(fatigue_score),
            status
        )

    # ==========================
    # DROWSINESS
    # ==========================

    def detect_drowsiness(
        self,
        eye_ratio
    ):

        if eye_ratio < 0.14:

            return "Drowsy"

        return "Alert"
    
    # ==========================
    # SLEEPINESS DETECTION
    # ==========================

    def detect_sleepiness(
        self,
        eye_ratio
    ):

        return self.detect_drowsiness(
            eye_ratio
        )
    
    # ==========================
    # ATTENTION ANALYSIS
    # ==========================

    def analyze_attention(
        self,
        eye_ratio,
        head_stable=True
    ):

        attention_score = 100

        # EYE ATTENTION
        if eye_ratio < 0.22:

            attention_score -= 40

        elif eye_ratio < 0.28:

            attention_score -= 20

        # HEAD STABILITY
        if not head_stable:

            attention_score -= 20

        # LIMITS
        attention_score = max(
            0,
            min(100, attention_score)
        )

        # STATUS
        if attention_score >= 80:

            status = "Highly Focused"

        elif attention_score >= 60:

            status = "Moderately Focused"

        else:

            status = "Low Attention"

        return (
            attention_score,
            status
        )
    
    # ==========================
    # EYE STRAIN ANALYSIS
    # ==========================

    def calculate_eye_strain(
        self,
        blink_rate,
        screen_time
    ):

        eye_strain_score = 0

        # LOW BLINK RATE
        if blink_rate < 10:

            eye_strain_score += 40

        elif blink_rate < 15:

            eye_strain_score += 20

        # SCREEN TIME
        if screen_time > 120:

            eye_strain_score += 40

        elif screen_time > 60:

            eye_strain_score += 20

        # STATUS
        if eye_strain_score < 30:

            status = "Low Eye Strain"

        elif eye_strain_score < 60:

            status = "Moderate Eye Strain"

        else:

            status = "High Eye Strain"

        return (
            eye_strain_score,
            status
        )
    
    # ==========================
    # AI STATE GENERATION
    # ==========================

    def generate_ai_state(
        self,
        fatigue_status,
        attention_status,
        eye_strain_status
    ):

        # HIGH RISK
        if (

            fatigue_status == "High Fatigue"

            or

            eye_strain_status == "High Eye Strain"

        ):

            ai_mode = "Health Protection"

            recommendation = (
                "Take an immediate break"
            )

        # LOW ATTENTION
        elif attention_status == "Low Attention":

            ai_mode = "Focus Recovery"

            recommendation = (
                "Reduce distractions"
            )

        # NORMAL
        else:

            ai_mode = "Focus Mode"

            recommendation = (
                "Maintain current workflow"
            )

        return {

            "ai_mode": ai_mode,

            "recommendation":
            recommendation
        }