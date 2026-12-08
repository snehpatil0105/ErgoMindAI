import math


# ==========================
# HEAD DIRECTION ANALYSIS
# ==========================

def detect_head_direction(

    nose_point,

    left_eye_point,

    right_eye_point
):

    # EYE CENTER
    eye_center_x = (

        left_eye_point[0] +

        right_eye_point[0]

    ) / 2

    eye_center_y = (

        left_eye_point[1] +

        right_eye_point[1]

    ) / 2

    # NOSE POSITION
    nose_x, nose_y = nose_point

    # DIFFERENCES
    horizontal_difference = (

        nose_x -

        eye_center_x
    )

    vertical_difference = (

        nose_y -

        eye_center_y
    )

    # ==========================
    # LEFT / RIGHT ANALYSIS
    # ==========================

    if horizontal_difference > 15:

        horizontal_status = (
            "Looking Right"
        )

    elif horizontal_difference < -15:

        horizontal_status = (
            "Looking Left"
        )

    else:

        horizontal_status = (
            "Centered"
        )

    # ==========================
    # DYNAMIC HEAD ANALYSIS
    # ==========================

    eye_to_nose_ratio = abs(
        vertical_difference
    )

    print(
        "HEAD OFFSET:",
        eye_to_nose_ratio
    )

    # LOOKING DOWN
    if eye_to_nose_ratio > 60:

        vertical_status = (
            "Looking Down"
        )

    # LOOKING UP
    elif eye_to_nose_ratio < 32:

        vertical_status = (
            "Looking Up"
        )

    # NEUTRAL
    else:

        vertical_status = (
            "Neutral"
        )
        
    return (

        horizontal_status,

        vertical_status
    )


class PostureAnalyzer:

    # ==========================
    # ANGLE CALCULATION
    # ==========================

    def calculate_angle(
        self,
        point1,
        point2
    ):

        x1, y1 = point1

        x2, y2 = point2

        angle = math.degrees(

            math.atan2(
                y2 - y1,
                x2 - x1
            )
        )

        return abs(angle)

    # ==========================
    # NECK POSTURE ANALYSIS
    # ==========================

    def analyze_posture(
        self,

        nose_point,

        left_shoulder_point,

        right_shoulder_point,

        left_ear_point,

        right_ear_point
    ):

        # ==========================
        # SHOULDER CENTER
        # ==========================

        shoulder_center_x = (

            left_shoulder_point[0] +

            right_shoulder_point[0]

        ) / 2

        shoulder_center_y = (

            left_shoulder_point[1] +

            right_shoulder_point[1]

        ) / 2

        # ==========================
        # HEAD CENTER
        # ==========================

        ear_center_x = (

            left_ear_point[0] +

            right_ear_point[0]

        ) / 2

        ear_center_y = (

            left_ear_point[1] +

            right_ear_point[1]

        ) / 2

        nose_x, nose_y = nose_point

        # ==========================
        # RELATIVE ANALYSIS
        # ==========================

        vertical_offset = (

            nose_y -

            ear_center_y
        )

        horizontal_offset = (

            nose_x -

            shoulder_center_x
        )

        neck_forward = abs(

            ear_center_x -

            shoulder_center_x
        )

        # ==========================
        # POSTURE CLASSIFICATION
        # ==========================

        if vertical_offset > 35:

            posture_status = (
                "Looking Down"
            )

            ergonomic_score = 58

        elif vertical_offset < -20:

            posture_status = (
                "Looking Up"
            )

            ergonomic_score = 52

        elif neck_forward > 40:

            posture_status = (
                "Forward Neck"
            )

            ergonomic_score = 65

        elif horizontal_offset > 45:

            posture_status = (
                "Leaning Right"
            )

            ergonomic_score = 62

        elif horizontal_offset < -45:

            posture_status = (
                "Leaning Left"
            )

            ergonomic_score = 62

        else:

            posture_status = (
                "Good Posture"
            )

            ergonomic_score = 92

        return (

            posture_status,

            ergonomic_score
        )
    # ==========================
    # SHOULDER BALANCE
    # ==========================

    def analyze_shoulder_balance(
        self,
        left_shoulder,
        right_shoulder
    ):

        height_difference = abs(

            left_shoulder[1] -

            right_shoulder[1]
        )

        # ANALYSIS
        if height_difference < 20:

            status = (
                "Balanced Shoulders"
            )

        elif height_difference < 40:

            status = (
                "Slight Shoulder Imbalance"
            )

        else:

            status = (
                "Uneven Shoulder Posture"
            )

        return (
            status,
            height_difference
        )

    # ==========================
    # BODY LEAN ANALYSIS
    # ==========================

    def analyze_body_lean(
        self,
        shoulder_point,
        hip_point
    ):

        horizontal_difference = abs(

            shoulder_point[0] -

            hip_point[0]
        )

        # ANALYSIS
        if horizontal_difference < 20:

            status = (
                "Straight Body Alignment"
            )

        elif horizontal_difference < 50:

            status = (
                "Slight Body Lean"
            )

        else:

            status = (
                "Leaning Posture"
            )

        return (
            status,
            horizontal_difference
        )

    # ==========================
    # ERGONOMIC SCORE
    # ==========================

    def calculate_ergonomic_score(
        self,
        neck_score,
        shoulder_difference,
        body_lean_difference
    ):

        # START WITH PERFECT SCORE
        score = 100

        # NECK PENALTY
        score -= (100 - neck_score) * 0.5

        # SHOULDER PENALTY
        score -= shoulder_difference * 0.3

        # BODY LEAN PENALTY
        score -= body_lean_difference * 0.3

        # LIMITS
        score = max(0, min(100, score))

        # STATUS
        if score >= 80:

            status = "Excellent Ergonomics"

        elif score >= 60:

            status = "Moderate Ergonomics"

        else:

            status = "Poor Ergonomics"

        return (
            round(score),
            status
        )