import os
import pty
import time
import sys

def main():
    # Create a pseudo-terminal pair
    master, slave = pty.openpty()
    s_name = os.ttyname(slave)

    print(f"Mock Smart Meter running on: {s_name}")
    with open("pty_name.txt", "w") as f:
        f.write(s_name)

    with open("sample_telegram.txt", "rb") as f:
        telegram = f.read().replace(b'\n', b'\r\n') # DSMR uses CRLF

    # Open the master side to write data
    try:
        while True:
            os.write(master, telegram)
            print(f"Sent telegram at {time.strftime('%H:%M:%S')}")
            sys.stdout.flush()
            time.sleep(5) # Send every 5 seconds
    except KeyboardInterrupt:
        print("\nStopping mock meter.")
    finally:
        os.close(master)
        os.close(slave)

if __name__ == "__main__":
    main()
