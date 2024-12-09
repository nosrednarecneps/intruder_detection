import RPi.GPIO as GPIO
from components.control_pin import ControlPin
from components.pin_number import PinNumber

class PassiveBuzzer:
    def __init__(self, pin_number: PinNumber, frequency: int = 1000):
        """Initialize the Passive Buzzer with a specific pin and frequency."""
        self.pin_number = pin_number
        self.control_pin = ControlPin(self.pin_number)  # Use ControlPin to manage the pin
        self.control_pin.set_direction(GPIO.OUT)  # Set the pin direction to output
        self.control_pin.assign_gpio_pin()  # Assign the pin to a GPIO pin on the Raspberry Pi
        self._frequency = frequency  # Set the initial frequency to 1000 Hz
        self._power = 50  # Set initial power to 50% duty cycle
        self.pwm = GPIO.PWM(self.pin_number.pin, self._frequency)  # Initialize PWM on the pin

    def setPower(self, power):
        """Set the power (duty cycle) of the passive buzzer."""
        if power in range(50, 101):
            self._power = power
            print(f"Passive buzzer at PIN {self.pin_number.pin} power set to {self._power}%")
        else:
            raise ValueError("Power can only be between 50% and 100%")
    
    def setFrequency(self, frequency):
        """Set the frequency of the passive buzzer."""
        if frequency in range(40, 5001):
            self._frequency = frequency
            self.pwm.ChangeFrequency(self._frequency)
            print(f"Passive buzzer at PIN {self.pin_number.pin} frequency set to {self._frequency}Hz")
        else:
            raise ValueError("Frequency can only be between 40Hz and 5000Hz")
    
    def start(self):
        """Start the passive buzzer (generates a sound)."""
        self.pwm.start(self._power)  # Start the PWM with the current power (duty cycle)
        print(f"Passive Buzzer on pin {self.pin_number.pin} started at {self._frequency}Hz.")
    
    def stop(self):
        """Stop the passive buzzer (turns off the sound)."""
        self.pwm.stop()
        print(f"Passive Buzzer on pin {self.pin_number.pin} stopped.")
    
    def cleanup(self):
        """Clean up the GPIO pin and stop the PWM."""
        self.pwm.stop()  # Stop the PWM signal
        self.control_pin.cleanup()  # Clean up the pin
        print(f"Passive Buzzer on pin {self.pin_number.pin} cleaned up.")
