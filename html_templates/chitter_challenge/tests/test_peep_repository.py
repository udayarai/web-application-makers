from datetime import datetime
from lib.peep_repository import PeepRepository
from lib.peep import Peep

"""
When we call PostRepository#all
We get a list of Post objects reflecting the seed data.
"""
def test_get_all_peeps(db_connection):
    db_connection.seed("seeds/chitter_database.sql")
    repository = PeepRepository(db_connection)

    peeps = repository.all()
    print(peeps)

    assert peeps == [
        Peep(1, 'This is my first peep. I am happy.', 1, datetime(2025, 11, 9, 17, 2, 0)),
        Peep(2, 'Just had my morning coffee ☕ Feeling great!', 2, datetime(2025, 11, 10, 8, 15, 0)),
        Peep(3, 'Working on my new project — excited to share soon!', 3, datetime(2025, 11, 10, 11, 45, 0)),
        Peep(4, 'It’s raining outside, perfect day for coding 🌧️', 4, datetime(2025, 11, 10, 14, 30, 0)),
        Peep(5, 'Weekend getaway to the coast was amazing 🌊', 5, datetime(2025, 11, 10, 18, 0, 0)),
        Peep(6, 'Learning Flask today — pretty fun so far!', 6, datetime(2025, 11, 10, 21, 10, 0)),
        Peep(7, 'Can’t believe how fast this week went by!', 1, datetime(2025, 11, 11, 9, 5, 0)),
        Peep(8, 'Just deployed my first web app 🎉', 3, datetime(2025, 11, 11, 13, 20, 0)),
        Peep(9, 'Reading a great book on Python best practices.', 5, datetime(2025, 11, 11, 17, 45, 0)),
        Peep(10, 'Late-night debugging session… wish me luck 😅', 2, datetime(2025, 11, 11, 23, 10, 0))
    ]

    