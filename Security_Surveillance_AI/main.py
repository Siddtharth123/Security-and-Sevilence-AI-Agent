import cv2
from motion_detector import detect_motion
from human_detector import detect_humans
from alert_manager import trigger_alert

def main():
    cap = cv2.VideoCapture(0)

    ret, prev_frame = cap.read()
    if not ret:
        print("Camera not accessible")
        return

    alert_triggered = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        motion_boxes = detect_motion(frame, prev_frame)
        human_boxes = detect_humans(frame)

        intrusion_detected = False

        # Draw motion boxes
        for (x, y, w, h) in motion_boxes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Draw human boxes
        for (x, y, w, h) in human_boxes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            intrusion_detected = True

        # AI Agent Decision
        if motion_boxes and intrusion_detected:
            cv2.putText(
                frame,
                "INTRUSION DETECTED",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

            # Trigger alert only once per intrusion
            if not alert_triggered:
                trigger_alert(frame)
                alert_triggered = True
        else:
            alert_triggered = False

        cv2.imshow("Security Surveillance AI Agent", frame)

        prev_frame = frame.copy()

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
