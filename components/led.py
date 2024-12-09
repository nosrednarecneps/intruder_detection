import RPi.GPIO as GPIO
from components.control_pin import ControlPin
from components.pin_number import PinNumber

class LED:
    def __init__(self, pin_number: PinNumber):
        """Initialize the LED with a specific pin."""
        self.pin_number = pin_number
        self.control_pin = ControlPin(self.pin_number)  # Use ControlPin to manage the pin
        self.control_pin.set_direction(GPIO.OUT)  # Set the pin direction to output
        self.control_pin.assign_gpio_pin()  # Assign the pin to a GPIO pin on the Raspberry Pi

    def turn_on(self):
        """Turn on the LED (set the pin to HIGH)."""
        self.control_pin.activate_pin()
        print(f"LED on pin {self.pin_number.pin} is turned ON.")

    def turn_off(self):
        """Turn off the LED (set the pin to LOW)."""
        self.control_pin.deactivate_pin()
        print(f"LED on pin {self.pin_number.pin} is turned OFF.")

    def toggle(self):
        """Toggle the LED state (turn it on if off, off if on)."""
        if GPIO.input(self.pin_number.pin) == GPIO.HIGH:
            self.turn_off()
        else:
            self.turn_on()

    def cleanup(self):
        """Clean up the GPIO pin used for the LED."""
        self.control_pin.cleanup()
        print(f"LED on pin {self.pin_number.pin} cleaned up.")
