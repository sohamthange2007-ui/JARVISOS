import os
import sys
import subprocess


# ==========================================================
# MJ OS — HUD LAUNCHER
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


def launch_mj():

    print()
    print("=" * 60)
    print("              ⚡ LAUNCHING MJ OS")
    print("=" * 60)

    main_file = os.path.join(
        BASE_DIR,
        "main.py"
    )

    if not os.path.exists(main_file):

        print("❌ main.py not found!")
        print(main_file)
        return False

    try:

        # Use the same Python interpreter currently running MJ
        subprocess.Popen(
            [
                sys.executable,
                main_file
            ],
            cwd=BASE_DIR
        )

        print("✅ MJ OS HUD launched!")
        return True

    except Exception as e:

        print("❌ Could not launch MJ OS:")
        print(e)

        return False


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    launch_mj()

