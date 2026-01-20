import cv2
from datetime import datetime
import os

def trigger_alert(frame):
    # Create logs folder if not exists
    if not os.path.exists("logs"):
        os.makedirs("logs")

    # Get current time
    now = datetime.now()
    timestamp = now.strftime("%d-%m-%Y_%H-%M-%S")

    # Save screenshot
    image_path = f"logs/intrusion_{timestamp}.jpg"
    cv2.imwrite(image_path, frame)

    # Write log file
    log_path = "logs/event_log.txt"
    with open(log_path, "a") as log:
        log.write(f"{timestamp} | INTRUSION DETECTED | Human Presence Confirmed\n")

    print("🚨 ALERT: Intrusion Detected!")
