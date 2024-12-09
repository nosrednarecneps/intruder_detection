import RPi.GPIO as GPIO
from components.pin_number import PinNumber  # Import the renamed class

class ControlPin:
    def __init__(self, pin_number: PinNumber):
        self.pin_number = pin_number
        self._direction = None
        GPIO.setmode(GPIO.BCM)  # Use BCM pin numbering
        
    def set_direction(self, direction):
        if direction not in [GPIO.IN, GPIO.OUT]:
            raise ValueError("Direction must be 'IN' or 'OUT'")
        self._direction = direction
        GPIO.setup(self.pin_number.pin, self._direction)  # Use self.pin_number.pin to get the pin number
        print(f"PIN {self.pin_number.pin} direction set to {direction}")
    
    def assign_gpio_pin(self):
        """ Assign the pin to a GPIO pin on the Raspberry Pi """
        try:
            pin = self.pin_number.pin  # Access the pin number through the PinNumber instance
            direction = self._direction
            if direction == GPIO.IN:
                GPIO.setup(pin, GPIO.IN)  # Configure the pin as input
            elif direction == GPIO.OUT:
                GPIO.setup(pin, GPIO.OUT)  # Configure the pin as output
            else:
                raise ValueError("Can only assign direction to 'IN' and 'OUT'")
            print(f"Pin {pin} has been assigned to a GPIO pin.")
        except ValueError as e:
            print(f"Error: {e}")
            
    def get_direction(self):
        """Get the current direction of the pin."""
        return self._direction
    
    def activate_pin(self):
        """Activate the GPIO pin (set it HIGH). This is only for output pins."""
        if self._direction != GPIO.OUT:
            raise ValueError("Cannot activate pin, direction is not GPIO.OUT")
        
        GPIO.output(self.pin_number.pin, GPIO.HIGH)  # Use self.pin_number.pin
        print(f"Pin {self.pin_number.pin} activated (set to HIGH).")

    def deactivate_pin(self):
        """Deactivate the GPIO pin (set it LOW). This is only for output pins."""
        if self._direction != GPIO.OUT:
            raise ValueError("Cannot deactivate pin, direction is not GPIO.OUT")
        
        GPIO.output(self.pin_number.pin, GPIO.LOW)  # Use self.pin_number.pin
        print(f"Pin {self.pin_number.pin} deactivated (set to LOW).")
    
    def cleanup(self):
        """Clean up the GPIO configuration."""
        GPIO.cleanup(self.pin_number.pin)  # Use self.pin_number.pin
        print(f"Pin {self.pin_number.pin} cleaned up.")
