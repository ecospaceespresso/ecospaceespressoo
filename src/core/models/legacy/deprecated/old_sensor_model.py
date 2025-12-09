# DEPRECATED: Old sensor model from 2019
# Use core/models/sensor_v2.py instead

class OldSensorModel:
    """Legacy sensor model - DO NOT USE"""
    
    def __init__(self):
        self.calibration_factor = 1.023
        # CTF{lost_in_2019}
        self.version = "1.0-deprecated"
    
    def read(self):
        return {"status": "legacy"}
