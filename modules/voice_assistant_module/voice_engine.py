import asyncio
import edge_tts
import tempfile
import os
import time

from playsound import playsound


class VoiceEngine:

    def __init__(self):

        self.cooldown = 0

        self.last_spoken_time = 0

        self.voice_enabled = True

    # ==========================
    # GENERATE VOICE
    # ==========================

    async def generate_voice(
        self,
        text,
        output_file
    ):

        communicate = edge_tts.Communicate(

            text,

            voice="en-US-AriaNeural"
        )

        await communicate.save(
            output_file
        )

    # ==========================
    # SPEAK
    # ==========================

    def speak(
        self,
        text
    ):

        if not self.voice_enabled:

            return

        current_time = time.time()

        # COOLDOWN
        if (
            current_time -
            self.last_spoken_time
        ) < self.cooldown:

            return

        self.last_spoken_time = (
            current_time
        )

        try:

            # TEMP FILE
            temp_file = None

            try:

                with tempfile.NamedTemporaryFile(
                    suffix=".mp3",
                    delete=False
                ) as file:

                    temp_file = file.name

                asyncio.run(
                    self.generate_voice(
                        text,
                        temp_file
                    )
                )

                playsound(temp_file)

            except Exception as error:

                print(f"Voice Error: {error}")

            finally:

                if temp_file and os.path.exists(temp_file):

                    try:
                        os.remove(temp_file)

                    except OSError:
                        pass

            # GENERATE SPEECH
            asyncio.run(

                self.generate_voice(

                    text,

                    temp_file
                )
            )

            # PLAY AUDIO
            playsound(temp_file)

            # DELETE FILE
            if os.path.exists(temp_file):

                os.remove(temp_file)

        except Exception as error:

            print(
                f"Voice Error: {error}"
            )

    # ==========================
    # ENABLE VOICE
    # ==========================

    def enable_voice(self):

        self.voice_enabled = True

    # ==========================
    # DISABLE VOICE
    # ==========================

    def disable_voice(self):

        self.voice_enabled = False