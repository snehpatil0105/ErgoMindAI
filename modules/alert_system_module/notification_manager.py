from plyer import notification

import time


class NotificationManager:

    def __init__(self):

        self.last_notification_time = 0

        self.cooldown = 10

    def send_notification(
        self,
        title,
        message
    ):

        current_time = time.time()

        # PREVENT SPAM
        if (
            current_time -
            self.last_notification_time
        ) < self.cooldown:

            return

        notification.notify(

            title=title,

            message=message,

            timeout=5
        )

        self.last_notification_time = (
            current_time
        )