#!/usr/bin/env python3
"""
Main sensor array interface
Manages multiple sensors and aggregates readings
"""

class SensorArray:
    def __init__(self, config):
        self.config = config
        self.sensors = []
        self.running = False
    
    def add_sensor(self, sensor):
        """Add sensor to array."""
        self.sensors.append(sensor)
    
    def run(self):
        """Start monitoring."""
        self.running = True
        while self.running:
            self.read_all()
    
    def read_all(self):
        """Read from all sensors."""
        for sensor in self.sensors:
            reading = sensor.read_temperature()
