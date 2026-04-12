import pytest
from src.tracker import WaterTracker

def test_add_water_success():
    tracker = WaterTracker(2000)
    tracker.add_water(500)
    assert tracker.consumed == 500

def test_add_water_negative_value():
    tracker = WaterTracker(2000)
    with pytest.raises(ValueError):
        tracker.add_water(-100)