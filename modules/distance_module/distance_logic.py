class DistanceAnalyzer:

    def estimate_distance_ratio(
        self,
        face_width,
        frame_width
    ):

        if frame_width == 0:
            return 0

        ratio = face_width / frame_width

        return ratio 
    
    def analyze_distance(
        self,
        ratio
    ):

        # VERY CLOSE
        if ratio > 0.32:

            return (
                "Too Close",
                "Move Away From Screen"
            )

        # IDEAL
        elif ratio > 0.18:

            return (
                "Optimal",
                "Perfect Distance"
            )

        # TOO FAR
        else:

            return (
                "Too Far",
                "Move Closer To Screen"
            )