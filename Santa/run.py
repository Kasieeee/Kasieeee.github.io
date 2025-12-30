import subprocess
import sys

def install_requirements():
    subprocess.check_call([
        sys.executable,
        "-m",
        "pip",
        "install",
        "-r",
        "requirements.txt"
    ])

def main():
    try:
        import matplotlib  # test import
    except ImportError:
        print("📦 Installing dependencies...")
        install_requirements()

    print("🎅 Launching Santa's optimizer...\n")

    subprocess.check_call([sys.executable, "main.py"])

if __name__ == "__main__":
    main()
