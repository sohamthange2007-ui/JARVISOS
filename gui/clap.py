
import time
import numpy as np
import sounddevice as sd


# ==========================================================
# MJ OS — LAPTOP MICROPHONE CLAP ACTIVATION
# ==========================================================

SAMPLE_RATE = 16000

# Your built-in laptop microphone (None = use system default)
MICROPHONE_DEVICE = None

# Start with a low threshold
CLAP_THRESHOLD = 0.08

# Minimum time between detections
MIN_CLAP_INTERVAL = 0.25

# Two claps required
REQUIRED_CLAPS = 2

# Both claps must happen within this time
MAX_CLAP_INTERVAL = 1.5


class ClapDetector:

    def __init__(self):

        self.clap_count = 0
        self.last_clap_time = 0
        self.first_clap_time = 0


    # ======================================================
    # AUDIO CALLBACK
    # ======================================================

    def audio_callback(
        self,
        indata,
        frames,
        time_info,
        status
    ):

        if status:
            print("\nAudio:", status)

        audio = indata[:, 0]

        # RMS volume
        level = float(
            np.sqrt(
                np.mean(audio ** 2)
            )
        )

        # Peak volume
        peak = float(
            np.max(
                np.abs(audio)
            )
        )

        now = time.time()

        # Show microphone activity
        print(
            f"\r🎤 Level: {level:.4f} | "
            f"Peak: {peak:.4f}",
            end=""
        )

        # --------------------------------------------------
        # CLAP DETECTION
        # --------------------------------------------------

        if level > CLAP_THRESHOLD:

            # Ignore repeated detection of same sound
            if now - self.last_clap_time < MIN_CLAP_INTERVAL:
                return

            # First clap
            if self.clap_count == 0:

                self.clap_count = 1
                self.first_clap_time = now
                self.last_clap_time = now

                print()
                print("👏 FIRST CLAP DETECTED")
                print("   Clap again!")

            # Second clap
            elif now - self.first_clap_time <= MAX_CLAP_INTERVAL:

                self.clap_count = 2
                self.last_clap_time = now

                print()
                print("👏 SECOND CLAP DETECTED")

            # Sequence too slow
            else:

                self.clap_count = 1
                self.first_clap_time = now
                self.last_clap_time = now

                print()
                print("👏 NEW FIRST CLAP")


    # ======================================================
    # WAIT FOR CLAP
    # ======================================================

    def wait_for_clap(self):

        self.clap_count = 0
        self.first_clap_time = 0
        self.last_clap_time = 0

        print()
        print("=" * 60)
        print("             MJ OS CLAP ACTIVATION")
        print("=" * 60)

        # Display selected microphone
        try:

            # Use explicit device index when set, otherwise use default
            device_to_query = (
                MICROPHONE_DEVICE
                if MICROPHONE_DEVICE is not None
                else sd.default.device
            )

            mic = sd.query_devices(device_to_query)

            print(f"🎤 Microphone: {mic['name']}")

        except Exception as e:

            print("Could not read microphone:", e)

        print()
        print("👏 Clap TWICE quickly.")
        print("🎤 MJ is listening for claps.")
        print("=" * 60)

        try:

            # If MICROPHONE_DEVICE is None, pass None to use default device
            with sd.InputStream(
                device=(MICROPHONE_DEVICE if MICROPHONE_DEVICE is not None else None),
                samplerate=SAMPLE_RATE,
                channels=1,
                dtype="float32",
                blocksize=1024,
                callback=self.audio_callback
            ):

                while True:

                    # Two claps
                    if self.clap_count >= REQUIRED_CLAPS:

                        print()
                        print()
                        print("=" * 60)
                        print("⚡⚡ CLAP ACTIVATION!")
                        print("✅ MJ ACTIVATED")
                        print("=" * 60)
                        print()

                        return True

                    # Timeout
                    if (
                        self.clap_count == 1
                        and
                        time.time() - self.first_clap_time
                        > MAX_CLAP_INTERVAL
                    ):

                        self.clap_count = 0

                        print()
                        print(
                            "⌛ Clap sequence timed out."
                        )

                    time.sleep(0.02)

        except Exception as e:

            print()
            print("❌ MICROPHONE ERROR")
            print(e)

            return False


# ==========================================================
# SIMPLE FUNCTION
# ==========================================================

_detector = ClapDetector()


def wait_for_clap():

    return _detector.wait_for_clap()


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print()
    print("MJ OS — LAPTOP MICROPHONE TEST")

    if wait_for_clap():

        print()
        print("🎤 MJ IS AWAKE!")

