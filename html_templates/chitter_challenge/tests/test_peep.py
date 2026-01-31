from lib.peep import Peep
from datetime import datetime

"""
Post constructs with id, peep, user_id, date_time
"""
def test_peep_constructs():
    peep = Peep(1, "this is a test peep", 1, datetime(2025, 11, 11, 22, 19, 55, 495590))
    assert peep.id == 1
    assert peep.peep == "this is a test peep"
    assert peep.user_id == 1
    assert peep.date_time == datetime(2025, 11, 11, 22, 19, 55, 495590)

def test_peeps_format_nicely():
    peep = Peep(1, "this is a test peep", 1, datetime(2025, 11, 11, 22, 19, 55, 495590))
    assert str(peep) == "Peep(1, this is a test peep, 1, 2025-11-11 22:19:55.495590)"

def test_peeps_are_equal():
    peep1 = Peep(1, "this is a test peep", 1, datetime(2025, 11, 11, 22, 19, 55, 495590))
    peep2 = Peep(1, "this is a test peep", 1, datetime(2025, 11, 11, 22, 19, 55, 495590))
    assert peep1 == peep2

#https://blog.finxter.com/5-best-ways-to-python-time-round-to-seconds/