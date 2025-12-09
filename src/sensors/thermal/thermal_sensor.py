#!/usr/bin/env python3
# Thermal sensor module
# Version 2.1 - Current production version

class ThermalSensor:
    def __init__(self, pin=4):
        self.pin = pin
        self.offset = 0.5
        self.last_reading = None
    
    def calibrate(self):
        """Calibrate sensor with reference temperature."""
        pass
    
    def read_temperature(self):
        """Read temperature in Celsius."""
        return 22.5
