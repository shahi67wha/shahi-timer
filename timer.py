import time
import sys
import winsound

def play_alarm():
    print("\n🔔 TIME'S UP! 🔔")
    # Play 5 alarm beeps (Frequency 1000 Hz, Duration 500 ms)
    for _ in range(5):
        winsound.Beep(1000, 500)
        time.sleep(0.1)

def start_timer():
    print("====================================")
    print("         SHAHI TIMER (Python)       ")
    print("====================================")

    try:
        if len(sys.argv) >= 2:
            seconds = int(sys.argv[1])
        else:
            time_str = input("Enter time in seconds (or MM:SS): ").strip()
            if ":" in time_str:
                parts = time_str.split(":")
                seconds = int(parts[0]) * 60 + int(parts[1])
            else:
                seconds = int(time_str)
    except Exception:
        print("Invalid input format. Please enter numbers.")
        return

    if seconds <= 0:
        print("Timer duration must be greater than 0.")
        return

    print(f"\nTimer started for {seconds} seconds. Press Ctrl+C to stop.\n")

    try:
        for remaining in range(seconds, 0, -1):
            mins, secs = divmod(remaining, 60)
            hrs, mins = divmod(mins, 60)

            if hrs > 0:
                time_format = f"{hrs:02d}:{mins:02d}:{secs:02d}"
            else:
                time_format = f"{mins:02d}:{secs:02d}"

            print(f"\rTime Remaining: {time_format}  ", end="", flush=True)
            time.sleep(1)

        play_alarm()
    except KeyboardInterrupt:
        print("\nTimer cancelled.")

if __name__ == "__main__":
    start_timer()
