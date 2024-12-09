import time
import RPi.GPIO as GPIO
from components.control_pin import ControlPin
from components.pin_number import PinNumber

class UltrasonicSensor:
    def __init__(self, trigger_pin: PinNumber, echo_pin: PinNumber):
        self.trigger_pin = trigger_pin
        self.echo_pin = echo_pin

        # ControlPin instances for trigger and echo pins
        self.trigger_pin_control = ControlPin(self.trigger_pin)
        self.echo_pin_control = ControlPin(self.echo_pin)

        # Set up the trigger pin as output and echo pin as input
        self.trigger_pin_control.set_direction(GPIO.OUT)
        self.echo_pin_control.set_direction(GPIO.IN)

    def send_pulse(self):
        """Send a short pulse to the trigger pin to initiate the ultrasonic sensor."""
        self.trigger_pin_control.activate_pin()
        time.sleep(0.00001)  # 10 microseconds pulse
        self.trigger_pin_control.deactivate_pin()

    def measure_distance(self):
        """Measure the distance by calculating the time it takes for the echo to return."""
        self.send_pulse()

        # Measure the duration of the echo pulse
        start_time = time.time()
        while GPIO.input(self.echo_pin.pin) == GPIO.LOW:
            start_time = time.time()
        
        while GPIO.input(self.echo_pin.pin) == GPIO.HIGH:
            stop_time = time.time()
        
        # Calculate the distance (speed of sound is ~34300 cm/s)
        elapsed_time = stop_time - start_time
        distance = (elapsed_time * 34300) / 2  # Distance in cm (time * speed of sound / 2 for round trip)
        
        return distance

    def cleanup(self):
        """Clean up the GPIO configuration for both pins."""
        self.trigger_pin_control.cleanup()
        self.echo_pin_control.cleanup()
        print("Ultrasonic sensor cleaned up.")
