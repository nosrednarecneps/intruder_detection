class PinNumber:
    def __init__(self, pin):
        self._pin = pin
        self._allocated = True  # Tracks whether the pin is allocated or not
    
    @property
    def pin(self):
        if not self._allocated:
            raise ValueError("Pin has been deallocated")
        return self._pin
    
    @pin.setter
    def pin(self, value):
        if not self._allocated:
            raise ValueError("Pin has been deallocated")
        self._pin = value
    
    @pin.deleter
    def pin(self):
        if not self._allocated:
            raise ValueError("Pin has already been deleted.")
        print("Deallocating pin...")
        self._allocated = False
        self._pin = None  # Clean up the pin data
        print("Pin has been deleted.")
    
    def del_pin(self):
        """Explicitly delete the pin (calls the @deleter)"""
        del self.pin  # This invokes the @deleter method of the pin property
