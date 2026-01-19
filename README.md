# Intruder Detection Device (IDD)

A Raspberry Pi-based security system that monitors distance using an ultrasonic sensor to detect intrusions. When motion is detected (an object gets too close), the system sends an email alert.

## Demo

Watch the project demonstration: [Video Demo](https://drive.google.com/file/d/1JLj2glMP9KZWdV8F5Tmw49kji8fQXYAK/view?usp=sharing)

## Features

- Distance-based motion detection using HC-SR04 ultrasonic sensor
- Email alert notifications when intrusion is detected
- Configurable timeout periods for monitoring sessions
- Settings management for distance sensitivity and email configuration
- Email verification system for security
- Interactive command-line interface

## Hardware Requirements

- Raspberry Pi
- HC-SR04 Ultrasonic Sensor
- LED
- Passive Buzzer
- Jumper wires and breadboard

## Software Requirements

- Python 3.11+
- Gmail account (for email alerts)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv

   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install aioconsole python-dotenv pytz RPi.GPIO
   ```

## Configuration

### 1. Configure Email Credentials

Edit `config/server.env` with your Gmail credentials:
```
SERVER_EMAIL=your-email@gmail.com
PASSWORD=your-app-password
```

**Note:** You must use a Gmail App Password, not your regular password. To create one:
1. Go to your Google Account settings
2. Navigate to Security > 2-Step Verification
3. Scroll down to "App passwords"
4. Generate a new app password for "Mail"

### 2. Configure System Settings

Edit `config/config.env` to customize:
```
EMAIL=recipient-email@example.com
VERIFIED=False
DEFAULT_DISTANCE=100
CHANGE_DISTANCE=2.5
WAIT_TIME=10.0
INTERVAL=1.0
CHECK_TIME=1
TRIG_PIN=11
ECHO_PIN=9
LED_PIN=3
BUZZER_PIN=4
```

| Setting | Description |
|---------|-------------|
| `EMAIL` | Email address to receive intrusion alerts |
| `VERIFIED` | Whether the email has been verified |
| `DEFAULT_DISTANCE` | Baseline distance reading (cm) |
| `CHANGE_DISTANCE` | Distance change threshold to trigger alert (cm) |
| `WAIT_TIME` | Initial wait time before starting detection (seconds) |
| `INTERVAL` | Check interval between sensor readings (seconds) |
| `TRIG_PIN` | GPIO pin for ultrasonic sensor trigger |
| `ECHO_PIN` | GPIO pin for ultrasonic sensor echo |
| `LED_PIN` | GPIO pin for LED indicator |
| `BUZZER_PIN` | GPIO pin for buzzer |

## Usage

1. **Start the application:**
   ```bash
   python main.py
   ```

2. **Main Menu Commands:**
   - `start` - Go to detection monitoring page
   - `settings` - Configure system parameters
   - `exit` - Quit the application
   - `help` - Show available commands

3. **Start Page Commands:**
   - `begin` - Start intrusion detection monitoring
   - `stop` - Stop monitoring
   - `back` - Return to main menu
   - `help` - Show available commands

4. **Settings Page Options:**
   - Configure distance sensitivity
   - Set up and verify email address
   - Set monitoring timeout (date and time)

## Project Structure

```
project/
├── main.py                 # Entry point
├── config/
│   ├── config.env          # System configuration
│   └── server.env          # Email server credentials
├── components/             # Hardware abstraction
│   ├── ultrasonic_sensor.py
│   ├── led.py
│   ├── passive_buzzer.py
│   ├── control_pin.py
│   └── pin_number.py
├── services/               # Business logic
│   ├── detection.py
│   ├── distance_manager.py
│   ├── timeout_for_detecting.py
│   ├── email_setup.py
│   ├── send_email.py
│   ├── env_manager.py
│   └── base_manager.py
└── console/                # CLI interface
    ├── home.py
    ├── start.py
    ├── settings.py
    ├── navigate.py
    ├── commands.py
    └── help.py
```

## How It Works

1. The ultrasonic sensor continuously measures the distance to objects in front of it
2. When an object comes closer than the configured threshold (`DEFAULT_DISTANCE - CHANGE_DISTANCE`), an intrusion is detected
3. Upon detection, the system:
   - Activates the LED and buzzer
   - Sends an email alert to the configured address
   - Stops monitoring
4. The system can also automatically stop at a configured timeout time

## Troubleshooting

- **Email not sending:** Ensure you're using a Gmail App Password, not your regular password
- **Sensor not reading:** Check GPIO pin connections and verify pin numbers in config
- **Permission errors on Raspberry Pi:** Run with `sudo python main.py`

## License

This project is open source and available under the MIT License.
