import secrets
import time


class OTPManager:

    def __init__(self):

        self.current_otp = None
        self.expiry_time = None
        self.failed_attempts = 0

    # GENERATE OTP
    def generate_otp(self):

        otp = str(
            secrets.randbelow(900000) + 100000
        )

        self.current_otp = otp
        self.expiry_time = time.time() + 300
        self.failed_attempts = 0

        return otp

    # VERIFY OTP
    def verify_otp(self, entered_otp):

        if self.current_otp is None:
            return False

        if self.expiry_time is None:
            return False

        if time.time() >= self.expiry_time:
            return False

        if self.failed_attempts >= 5:
            return False

        if entered_otp == self.current_otp:

            self.current_otp = None
            self.expiry_time = None

            return True

        self.failed_attempts += 1

        return False