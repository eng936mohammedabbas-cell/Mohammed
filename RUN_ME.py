import os
import sys
import subprocess
import importlib.util

def check_and_launch():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)
    print("=" * 64)
    print("  EC-EO Batch Engineering Simulator (Complete Dual-OPEX Edition)")
    print("  Chemical Engineering Dept. - University of Babylon")
    print("=" * 64)
    print()

    required = ["streamlit", "numpy", "pandas", "sklearn", "scipy", "matplotlib", "plotly", "openpyxl", "docx"]
    missing = [pkg for pkg in required if importlib.util.find_spec(pkg) is None]

    if missing:
        print(f"[1/2] Installing missing libraries: {', '.join(missing)} ...")
        req_file = os.path.join(base_dir, "requirements.txt")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", req_file])
        except Exception as exc:
            print("\n[ERROR] Failed to install libraries. Check your Internet connection.")
            print("Details:", exc)
            input("\nPress Enter to exit...")
            return
    else:
        print("[1/2] All required libraries are installed and ready.")

    app_file = os.path.join(base_dir, "app_2_3.py")
    print("[2/2] Starting Streamlit server and opening browser...")
    print("(Keep this console window open while using the simulator)")
    print()
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", app_file,
            "--server.headless", "false",
            "--browser.gatherUsageStats", "false"
        ])
    except Exception as exc:
        print("\n[ERROR] Could not launch Streamlit:", exc)
    input("\nPress Enter to close this window...")

if __name__ == "__main__":
    check_and_launch()
