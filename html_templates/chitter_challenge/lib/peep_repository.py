from lib.peep import Peep

class PeepRepository():
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * FROM peeps')
        peeps = []
        for row in rows:
            item = Peep(row["id"], row["peep"], row["user_id"], row["date_time"])
            peeps.append(item)
        return peeps