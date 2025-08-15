# 🔋 Battery Alert for Ubuntu (Auto Background Notification)

This script runs in the background and **alerts you when your battery reaches 90% while charging**, via **desktop notification + alarm sound**. Automatically starts at boot using `systemd`.

---

## 🚀 Features

- Auto-starts at system boot
- Checks battery every minute
- Triggers alert when battery is ≥ 90% **and charging**
- Notification + sound alert
- Safe Python virtual environment usage
- Designed for Ubuntu 24.04+ (PEP 668 safe)

---

## ✅ Requirements

- Python 3
- Virtual Environment
- System packages:
- Ubuntu 22.04+ (Tested on Ubuntu 22.04 and 24.04)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/vishalrathore8oct/battery-alert.git
cd battery-alert
```

### 2. Create a Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install psutil
```

### 4. Make Your Script Executable

Ensure your Python script (e.g., `battery_alert.py`) is located in the root of the cloned directory and is executable.

```bash
chmod +x battery_alert.py
```

### 5. Create the systemd Service File

Create a file at `/etc/systemd/system/battery-alert.service` with the following content:

```ini
[Unit]
Description=Battery Alert Service
After=multi-user.target

[Service]
Type=simple
ExecStart=/home/YOUR_USERNAME/battery-alert/venv/bin/python /home/YOUR_USERNAME/battery-alert/battery_alert.py
Restart=on-failure
User=YOUR_USERNAME
Environment=DISPLAY=:0
Environment=XDG_RUNTIME_DIR=/run/user/1000

[Install]
WantedBy=default.target

```

### 4. Edit & Install the systemd service


```bash
ExecStart=/home/YOUR_USERNAME/battery-alert/venv/bin/python /home/YOUR_USERNAME/battery-alert/battery_alert.py

User=YOUR_USERNAME
```

Edit battery-alert.service and replace your username and path:

### 3. Copy the service file in System:

```bash
sudo cp battery-alert.service /etc/systemd/system/
```

### 6. Enable and Start the Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable battery-alert.service
sudo systemctl start battery-alert.service
```

### 7. Check Service Status

```bash
systemctl status battery-alert.service
```

You should see `Active: active (running)` if everything is correct.

---

## Notes

- To debug errors, run your script manually first:  
  ```bash
  source venv/bin/activate

  python battery_alert.py
  ```

---

## License

MIT License