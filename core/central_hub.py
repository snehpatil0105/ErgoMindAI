import cv2
import mediapipe as mp
import time

from core.shared_state import SharedState


# EYE MODULE
from modules.eye_tracking_module.eye_logic import EyeAnalyzer

# FATIGUE MODULE
from modules.fatigue_module.fatigue_logic import (
    FatigueAnalyzer
)

# POSTURE MODULE
from modules.posture_module.posture_logic import (
    PostureAnalyzer,

    detect_head_direction
)

# DISTANCE MODULE
from modules.distance_module.distance_logic import DistanceAnalyzer

# AI DECISION MODULE
from modules.ai_decision_module.decision_logic import (
    AIDecisionEngine
)

#Mobile Detector
from modules.mobile_detection_module.mobile_detector import (
    MobileDetector
)

class CentralHub:

    def __init__(self, shared_state):

        self.cap = cv2.VideoCapture(0)

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)

        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        if not self.cap.isOpened():

            print("ERROR: Webcam not accessible")

            exit()

        # ==========================
        # SHARED STATE
        # ==========================

        self.state = shared_state

        # ==========================
        # AI MODULES
        # ==========================

        self.eye_analyzer = EyeAnalyzer()

        self.fatigue_analyzer = FatigueAnalyzer()

        self.posture_analyzer = PostureAnalyzer()

        self.distance_analyzer = DistanceAnalyzer()

        self.ai_engine = AIDecisionEngine()

        # MOBILE DETECTOR
        self.mobile_detector = (
            MobileDetector()
        )

        # ==========================
        # MEDIAPIPE
        # ==========================

        self.face_mesh = (
            mp.solutions.face_mesh.FaceMesh(
                static_image_mode=False,
                max_num_faces=5,
                refine_landmarks=True
            )
        )

        self.pose = mp.solutions.pose.Pose()

    def run(self):
        try:
            self._run_loop()
        finally:
            self.state.camera_active = False
            self.state.ai_active = False
            self.state.current_frame = None
            self.state.face_count = 0
            self.state.fps = 0
            self.cap.release()
            self.face_mesh.close()
            self.pose.close()

    def _run_loop(self):

        # LEFT EYE
        LEFT_EYE_TOP = 159
        LEFT_EYE_BOTTOM = 145
        LEFT_EYE_LEFT = 33
        LEFT_EYE_RIGHT = 133

        # RIGHT EYE
        RIGHT_EYE_TOP = 386
        RIGHT_EYE_BOTTOM = 374
        RIGHT_EYE_LEFT = 362
        RIGHT_EYE_RIGHT = 263

        # FACE WIDTH
        LEFT_FACE = 234
        RIGHT_FACE = 454

        frame_counter = 0

        phone_detected = False
        mobile_time = 0

        prev_time = time.time()

        session_start = time.time()

        distance_status = "Optimal"

        posture_status = "Good Posture"

        fatigue_status = "Low"

        while self.state.app_running:

            current_alert_priority = 0

            ret, frame = self.cap.read()

            if not ret or frame is None or frame.size == 0:
                self.state.current_frame = None
                self.state.face_count = 0
                self.state.fps = 0
                self.state.camera_active = False
                self.state.ai_active = False
                time.sleep(0.1)
                continue

            self.state.camera_active = True
            self.state.ai_active = True

            frame = cv2.flip(frame, 1)

            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            # ==========================
            # MOBILE DETECTION
            # ==========================

            frame_counter += 1

            try:

                # RUN YOLO EVERY 5 FRAMES
                if frame_counter % 3 == 0:

                    phone_detected, mobile_time = (
                        self.mobile_detector.detect_mobile(
                            frame
                        )
                    )

                    self.state.mobile_detected = (
                        phone_detected
                    )

                    self.state.mobile_usage_time = (
                        mobile_time
                    )

                else:

                    phone_detected = (
                        self.state.mobile_detected
                    )

                    mobile_time = (
                        self.state.mobile_usage_time
                    )

            except Exception as e:

                print("MOBILE DETECTION ERROR:", e)

                phone_detected = False

                mobile_time = 0

            # ==========================
            # FACE DETECTION
            # ==========================

            face_results = (
                self.face_mesh.process(rgb_frame)
            )

            # ==========================
            # MOBILE STATUS UPDATE
            # ==========================

            if phone_detected:

                self.state.mobile_status = (
                    f"Using Phone ({int(mobile_time)}s)"
                )

                # ==========================
                # MOBILE ALERT ENGINE
                # ==========================
                if mobile_time >= (
                    self.state.mobile_alert_time
                ):

                    if (
                        time.time() -
                        self.state.last_alert_time
                    ) > 5:

                        if current_alert_priority < 4:

                            self.state.alert_message = (
                                "Mobile distraction detected!"
                            )

                            self.state.alert_visible_until = (
                                time.time() + 4
                            )

                            self.state.alert_level = "Warning"

                            current_alert_priority = 4

                            self.state.last_alert_time = (
                                time.time()
                            )

                cv2.putText(

                    frame,

                    "MOBILE DETECTED",

                    (35, 125),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.8,

                    (255, 255, 255),

                    2
                )

            else:

                self.state.mobile_status = "None"

                self.state.last_mobile_alert = 0

            # ==========================
            # POSE DETECTION
            # ==========================

            pose_results = (
                self.pose.process(rgb_frame)
            )

            # DEFAULTS
            average_ratio = 0.3
            ergonomic_score = 80

            face_position = "No Face Detected"

            horizontal_state = "Center"
            vertical_state = "Neutral"

            # ==========================
            # FACE ANALYSIS
            # ==========================

            self.state.face_count = 0
            if face_results.multi_face_landmarks:

                # ==========================
                # MULTIPLE FACE DETECTION
                # ==========================

                face_count = len(

                    face_results.multi_face_landmarks
                )

                self.state.face_count = face_count

                # DEFAULT STATUS
                analyzed_person = (
                    "Center Person"
                )

                # ALERT
                if face_count > 1:

                    cv2.putText(

                        frame,

                        "MULTIPLE FACES DETECTED",

                        (30, 140),

                        cv2.FONT_HERSHEY_SIMPLEX,

                        0.9,

                        (0, 0, 255),

                        3
                    )

                    cv2.putText(

                        frame,

                        f"{face_count} Faces Found",

                        (30, 180),

                        cv2.FONT_HERSHEY_SIMPLEX,

                        0.8,

                        (0, 165, 255),

                        2
                    )

                for index, face_landmarks in enumerate(
                    face_results.multi_face_landmarks
                ):

                    landmarks = (
                        face_landmarks.landmark
                    )

                    # ==========================
                    # PRIMARY USER ANALYSIS
                    # ==========================

                    if index == 0:
                        
                        analyzed_person = (
                            "Primary User"
                        )
                        self.state.active_face = analyzed_person

                    else:

                        analyzed_person = (
                            f"Secondary Face {index}"
                        )
                    
                    nose_landmark = landmarks[1]

                    nose_x = int(

                        nose_landmark.x *

                        frame.shape[1]
                    )

                    frame_width = frame.shape[1]

                    if nose_x < frame_width * 0.3:

                        face_position = "Left Person"

                    elif nose_x > frame_width * 0.7:

                        face_position = "Right Person"

                    else:

                        face_position = "Center Person"

                    # LEFT EYE
                    left_top = landmarks[
                        LEFT_EYE_TOP
                    ]

                    left_bottom = landmarks[
                        LEFT_EYE_BOTTOM
                    ]

                    left_left = landmarks[
                        LEFT_EYE_LEFT
                    ]

                    left_right = landmarks[
                        LEFT_EYE_RIGHT
                    ]

                    # RIGHT EYE
                    right_top = landmarks[
                        RIGHT_EYE_TOP
                    ]

                    right_bottom = landmarks[
                        RIGHT_EYE_BOTTOM
                    ]

                    right_left = landmarks[
                        RIGHT_EYE_LEFT
                    ]

                    right_right = landmarks[
                        RIGHT_EYE_RIGHT
                    ]

                    # POINTS
                    left_top_point = (
                        int(left_top.x * frame.shape[1]),
                        int(left_top.y * frame.shape[0])
                    )

                    left_bottom_point = (
                        int(left_bottom.x * frame.shape[1]),
                        int(left_bottom.y * frame.shape[0])
                    )

                    left_left_point = (
                        int(left_left.x * frame.shape[1]),
                        int(left_left.y * frame.shape[0])
                    )

                    left_right_point = (
                        int(left_right.x * frame.shape[1]),
                        int(left_right.y * frame.shape[0])
                    )

                    right_top_point = (
                        int(right_top.x * frame.shape[1]),
                        int(right_top.y * frame.shape[0])
                    )

                    right_bottom_point = (
                        int(right_bottom.x * frame.shape[1]),
                        int(right_bottom.y * frame.shape[0])
                    )

                    right_left_point = (
                        int(right_left.x * frame.shape[1]),
                        int(right_left.y * frame.shape[0])
                    )

                    right_right_point = (
                        int(right_right.x * frame.shape[1]),
                        int(right_right.y * frame.shape[0])
                    )

                    # EYE RATIOS
                    left_ratio = (
                        self.eye_analyzer.calculate_eye_ratio(
                            left_top_point,
                            left_bottom_point,
                            left_left_point,
                            left_right_point
                        )
                    )

                    right_ratio = (
                        self.eye_analyzer.calculate_eye_ratio(
                            right_top_point,
                            right_bottom_point,
                            right_left_point,
                            right_right_point
                        )
                    )

                    average_ratio = (
                        left_ratio + right_ratio
                    ) / 2

                    # EYE STATUS
                    eye_status = (
                        self.eye_analyzer.detect_blink(
                            average_ratio
                        )
                    )

                    self.state.eye_status = (
                        eye_status
                    )

                    # FATIGUE
                    fatigue_score, fatigue_status = (
                        self.fatigue_analyzer
                        .calculate_fatigue_level(
                            average_ratio,
                            ergonomic_score,
                            80
                        )
                    )

                    self.state.fatigue_level = (
                        fatigue_status
                    )

                    # ==========================
                    # FATIGUE ALERT ENGINE
                    # ==========================

                    if fatigue_status in ["Moderate", "High"]:

                        if self.state.last_fatigue_alert == 0:

                            self.state.last_fatigue_alert = (
                                time.time()
                            )

                        fatigue_elapsed = (
                            time.time() -
                            self.state.last_fatigue_alert
                        )

                        if fatigue_elapsed >= (
                            self.state.fatigue_alert_time
                        ):
                            if (
                                time.time() -
                                self.state.last_alert_time
                            ) > 5:
                                if current_alert_priority < 3:

                                    self.state.alert_message = (
                                        "Fatigue level increasing!"
                                    )

                                    self.state.alert_visible_until = (
                                        time.time() + 4
                                    )

                                    self.state.alert_level = "Warning"

                                    current_alert_priority = 3

                                    self.state.last_alert_time = (
                                        time.time()
                                    )

                    else:

                        self.state.last_fatigue_alert = 0

                    fatigue_map = {
                        "Low": 2,
                        "Moderate": 5,
                        "High": 8,
                        "Analyzing": 0
                    }

                    current_second = int(time.time())

                   
                    # DISTANCE
                    left_face = landmarks[
                        LEFT_FACE
                    ]

                    right_face = landmarks[
                        RIGHT_FACE
                    ]

                    left_face_point = (
                        int(left_face.x * frame.shape[1]),
                        int(left_face.y * frame.shape[0])
                    )

                    right_face_point = (
                        int(right_face.x * frame.shape[1]),
                        int(right_face.y * frame.shape[0])
                    )

                    face_width = abs(
                        right_face_point[0] -
                        left_face_point[0]
                    )

                    frame_width = frame.shape[1]

                    distance_ratio = (
                        self.distance_analyzer
                        .estimate_distance_ratio(
                            face_width,
                            frame_width
                        )
                    )

                    distance_status, _ = (
                        self.distance_analyzer
                        .analyze_distance(
                            distance_ratio
                        )
                    )

                    self.state.distance_status = (
                        distance_status
                    )

                    # ==========================
                    # DISTANCE ALERT ENGINE
                    # ==========================

                    if distance_status == "Too Close":

                        if self.state.last_distance_alert == 0:

                            self.state.last_distance_alert = (
                                time.time()
                            )

                        elapsed_distance = (
                            time.time() -
                            self.state.last_distance_alert
                        )

                        if elapsed_distance >= (
                            self.state.close_screen_alert_time
                        ):
                            if (
                                time.time() -
                                self.state.last_alert_time
                            ) > 5:

                                if current_alert_priority < 1:

                                    self.state.alert_message = (
                                        "You are too close to the screen!"
                                    )

                                    self.state.alert_visible_until = (
                                        time.time() + 4
                                    )

                                    self.state.alert_level = "Warning"

                                    current_alert_priority = 1

                                    self.state.last_alert_time = (
                                        time.time()
                                    )

                    else:

                        self.state.last_distance_alert = 0

            # ==========================
            # POSTURE ANALYSIS
            # ==========================

            if pose_results.pose_landmarks:

                landmarks = (
                    pose_results
                    .pose_landmarks
                    .landmark
                )

                # LEFT SHOULDER
                left_shoulder = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.LEFT_SHOULDER
                ]

                # RIGHT SHOULDER
                right_shoulder = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.RIGHT_SHOULDER
                ]

                # LEFT EAR
                left_ear = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.LEFT_EAR
                ]

                # RIGHT EAR
                right_ear = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.RIGHT_EAR
                ]

                # NOSE
                nose = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.NOSE
                ]

                # LEFT EYE
                left_eye = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.LEFT_EYE
                ]

                # RIGHT EYE
                right_eye = landmarks[
                    mp.solutions.pose
                    .PoseLandmark.RIGHT_EYE
                ]

                left_shoulder_point = (

                    int(left_shoulder.x * frame.shape[1]),

                    int(left_shoulder.y * frame.shape[0])
                )

                right_shoulder_point = (

                    int(right_shoulder.x * frame.shape[1]),

                    int(right_shoulder.y * frame.shape[0])
                )

                left_ear_point = (

                    int(left_ear.x * frame.shape[1]),

                    int(left_ear.y * frame.shape[0])
                )

                right_ear_point = (

                    int(right_ear.x * frame.shape[1]),

                    int(right_ear.y * frame.shape[0])
                )

                nose_point = (

                    int(nose.x * frame.shape[1]),

                    int(nose.y * frame.shape[0])
                )

                left_eye_point = (

                    int(left_eye.x * frame.shape[1]),

                    int(left_eye.y * frame.shape[0])
                )

                right_eye_point = (

                    int(right_eye.x * frame.shape[1]),

                    int(right_eye.y * frame.shape[0])
                )

                posture_status, ergonomic_score = (

                    self.posture_analyzer
                    .analyze_posture(

                        nose_point,

                        left_shoulder_point,

                        right_shoulder_point,

                        left_ear_point,

                        right_ear_point
                    )
                )

                # ==========================
                # HEAD DIRECTION ANALYSIS
                # ==========================

                horizontal_state, vertical_state = (

                    detect_head_direction(

                        nose_point,

                        left_eye_point,

                        right_eye_point
                    )
                )

                self.state.posture_status = (
                    posture_status
                )

                # ==========================
                # STABLE POSTURE ALERT ENGINE
                # ==========================

                bad_posture_states = [

                    "Leaning Left",

                    "Leaning Right",

                    "Looking Down",

                    "Looking Up",

                    "Slouching",

                    "Bad Posture"
                ]

                if posture_status in bad_posture_states:

                    if self.state.bad_posture_start == 0:

                        self.state.bad_posture_start = (
                            time.time()
                        )

                    posture_duration = (

                        time.time() -

                        self.state.bad_posture_start
                    )

                    if posture_duration >= (
                        self.state.posture_alert_time
                    ):

                        if (
                            time.time() -
                            self.state.last_alert_time
                        ) > 5:

                            if current_alert_priority < 2:

                                self.state.alert_message = (
                                    "Please correct your posture"
                                )

                                self.state.alert_visible_until = (
                                    time.time() + 5
                                )

                                self.state.alert_level = "Warning"

                                current_alert_priority = 2

                                self.state.last_alert_time = (
                                    time.time()
                                )

                else:

                    self.state.bad_posture_start = 0

                self.state.ergonomic_score = (
                    ergonomic_score
                )

                current_time = time.time()

                self.state.head_horizontal = (
                    horizontal_state
                )

                self.state.head_vertical = (
                    vertical_state
                )

                self.state.head_position = (
                    vertical_state
                )

            # ==========================
            # AI DECISION
            # ==========================

            priority, action, ai_mode = (
                self.ai_engine.make_decision(
                    self.state.fatigue_level,
                    "Moderate Eye Strain",
                    self.state.posture_status,
                    "Focus Mode",
                    self.state.distance_status
                )
            )

            self.state.ai_action = action

            self.state.ai_mode = ai_mode

            # ==========================
            # FINAL FRAME UPDATE
            # ==========================

            self.state.current_frame = frame.copy()

            current_time = time.time()

            elapsed = int(
                current_time - session_start
            )

            if (
                current_time -
                self.state.last_break_alert
            ) > self.state.break_reminder_time:

                if (
                    time.time() -
                    self.state.last_alert_time
                ) > 5:
                    
                    if current_alert_priority < 1:

                        self.state.alert_message = (
                            "Time to take a short break!"
                        )

                        current_alert_priority = 1

                        self.state.alert_visible_until = (
                            time.time() + 4
                        )

                        self.state.alert_level = "Reminder"

                        self.state.last_break_alert = (
                            current_time
                        )

                        self.state.last_alert_time = (
                            time.time()
                        )

            hours = elapsed // 3600

            minutes = (elapsed % 3600) // 60

            self.state.focus_time = (
                f"{hours}h {minutes}m"
            )

            fps = int(
                1 / (current_time - prev_time + 0.0001)
            )

            prev_time = current_time

            self.state.fps = fps

            # RESET ALERT IF EVERYTHING NORMAL
            if (
                time.time() >
                self.state.alert_visible_until
            ):

                if (

                    distance_status != "Too Close"

                    and posture_status == "Good Posture"

                    and fatigue_status == "Low"

                    and not phone_detected
                ):
                    
                    pass
                    
            # SMALL LOOP DELAY
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

if __name__ == "__main__":

    state = SharedState()

    app = CentralHub(state)

    app.run()