class User: 
    def __init__(self, user_id, email, password, name, username):
        self.user_id = user_id
        self.email = email
        self.password = password
        self.name = name
        self.username = username

    def __repr__(self):
        return f"User({self.user_id}, {self.email}, {self.password}, {self.name}, {self.username})"
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__