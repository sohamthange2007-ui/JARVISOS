import time
import subprocess
import sys
import os

try:
    # Import from the local package
    from gui.clap import wait_for_clap
except Exception as e:
    print("❌ Error: could not import `wait_for_clap` from gui.clap:", e)
    sys.exit(1)


# ==========================================================
# MJ OS — BACKGROUND CLAP ACTIVATION
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MAIN_FILE = os.path.join(
    BASE_DIR,
    "main.py"
)


def launch_mj():

    print()
    print("=" * 60)
    print("⚡ TWO CLAPS DETECTED")
    print("🚀 LAUNCHING MJ OS...")
    print("=" * 60)

    try:

        subprocess.Popen(
            [
                sys.executable,
                MAIN_FILE
            ],
            cwd=BASE_DIR
        )

        print("✅ MJ OS HUD launched.")

    except Exception as e:

        print("❌ MJ launch error:")
        print(e)


def main():

    print()
    print("=" * 60)
    print("          MJ OS BACKGROUND ACTIVATION")
    print("=" * 60)
    print()
    print("🎤 Microphone monitoring active.")
    print("👏👏 Clap twice to open MJ OS.")
    print()

    while True:

        activated = wait_for_clap()

        if activated:

            launch_mj()

            # Prevent accidental immediate relaunch
            time.sleep(3)


if __name__ == "__main__":

    main()
