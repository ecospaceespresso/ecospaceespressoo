import pytest
from unittest.mock import Mock, patch

def test_sensor_initialization():
    """Test that sensor initializes correctly."""
    from core.models.legacy.deprecated.old_sensor_model import OldSensorModel
    sensor = OldSensorModel()
    assert sensor.version == "1.0-deprecated"

def test_legacy_read():
    """Test legacy sensor read (should not be used)."""
    # This test exists for backwards compatibility only
    # CTF{wrong_way} - this is just a test comment
    pass

# Most old tests are removed
# Only kept these legacy tests for reference
