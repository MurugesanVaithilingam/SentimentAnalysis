import subprocess
import sys

def main():
    print("Starting HYBRID DEEP LEARNING MODEL FOR SENTIMENT ANALYSIS IN YOUTUBE VIDEO AND TWITTER COMMENTS Dashboard...")
    try:
        # Using sys.executable -m streamlit is more robust on Windows
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app/main.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] Dashboard crashed with exit code {e.returncode}")
        print("Please check the logs above for the specific error.")
    except KeyboardInterrupt:
        print("\nStopping application.")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
