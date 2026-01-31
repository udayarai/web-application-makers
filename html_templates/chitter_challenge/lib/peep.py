from datetime import datetime

class Peep:
    def __init__(self, id, peep, user_id, date_time = None):
        self.id = id
        self.peep = peep
        self.user_id = user_id
        self.date_time = date_time or datetime.now()
        

    def __repr__(self):
        return f"Peep({self.id}, {self.peep}, {self.user_id}, {self.date_time})"
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
        
