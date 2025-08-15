import psutil
import time
import os

CHECK_INTERVAL = 60  # in seconds
ALERT_REPEAT_LIMIT = 5

def send_notification():
    os.system("notify-send 'Battery Alert ⚡' 'Battery is 95%+ and still charging. Please unplug the charger.'")

def play_sound():
    os.system("paplay /usr/share/sounds/freedesktop/stereo/alarm-clock-elapsed.oga")

def monitor():
    alert_count = 0
    while True:
        battery = psutil.sensors_battery()
        if battery:
            percent = battery.percent
            charging = battery.power_plugged

            if percent >= 95 and charging:
                send_notification()
                play_sound()
                alert_count += 1
                if alert_count >= ALERT_REPEAT_LIMIT:
                    time.sleep(CHECK_INTERVAL * 5)
                    alert_count = 0
            else:
                alert_count = 0

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    monitor()
