import time

class SharedState:

    def __init__(self):

        self.fps = 0

        # ==========================================
        # LIVE TRACKING STATES
        # ==========================================

        self.head_position = "Neutral"

        self.distance_status = "Optimal"

        self.mobile_status = "None"

        # ==========================
        # POSTURE SYSTEM
        # ==========================

        self.posture_status = (
            "Analyzing"
        )

        self.head_horizontal = (
            "Centered"
        )

        self.head_vertical = (
            "Neutral"
        )

        self.ergonomic_score = 100

        # ==========================
        # EYE + FATIGUE SYSTEM
        # ==========================

        self.eye_status = (
            "Analyzing"
        )

        self.fatigue_level = (
            "Analyzing"
        )

        self.attention_status = (
            "Monitoring"
        )

        # ==========================
        # PRODUCTIVITY SYSTEM
        # ==========================

        self.productivity_score = 0

        self.focus_time = "0h 0m"

        self.current_category = "Neutral"

        self.productive_minutes = 0

        self.distracting_minutes = 0

        self.neutral_minutes = 0

        # ==========================
        # ANALYTICS HISTORY
        # ==========================

        self.productivity_history = []

        self.fatigue_history = []

        self.screen_time_history = []

        self.weekly_usage = [
            0, 0, 0, 0, 0, 0, 0
        ]

        self.distraction_detected = False

        # ==========================
        # MOBILE DETECTION
        # ==========================

        self.mobile_detected = False

        self.mobile_usage_time = 0

        self.phone_confidence = 0

        # ==========================
        # FACE ANALYSIS
        # ==========================

        self.face_count = 0

        self.active_face = (
            "Unknown"
        )
        # ==========================
        # USER PROFILE SYSTEM
        # ==========================

        self.user_id = None

        self.username = "Guest"

        self.email = ""

        self.face_verified = False

        self.verified_face_path = ""

        self.unknown_face_detected = False

        self.focus_paused = False
        
        # ==========================
        # AI SYSTEM
        # ==========================

        self.ai_action = (
            "Monitoring"
        )

        self.ai_mode = (
            "Normal"
        )

        self.context_status = (
            "Unknown"
        )

        # ==========================
        # ALERT SYSTEM
        # ==========================

        self.alert_message = ""

        self.alert_level = "Normal"

        # ==========================
        # SYSTEM STATUS
        # ==========================

        self.camera_active = False

        self.ai_active = False

        self.app_running = True

        # ==========================
        # FRAME BUFFER
        # ==========================

        self.current_frame = None

        self.fps = 0

        # ==========================
        # ALERT SETTINGS
        # ==========================

        self.close_screen_alert_time = 5

        self.fatigue_alert_time = 60

        self.posture_alert_time = 20

        self.mobile_alert_time = 15

        self.break_reminder_time = 1800

        self.alert_type = "Popup"

        self.last_break_alert = time.time()

        self.last_posture_alert = 0

        self.bad_posture_start = 0

        self.last_distance_alert = 0

        self.last_fatigue_alert = 0

        self.last_mobile_alert = 0

        self.last_alert_time = 0

        self.alert_visible_until = 0

        self.last_face_seen = 0

        # ==========================
        # NOTIFICATION COOLDOWNS
        # ==========================

        self.notification_cooldowns = {

            "posture": 0,

            "fatigue": 0,

            "distance": 0,

            "mobile": 0,

            "break": 0
        }