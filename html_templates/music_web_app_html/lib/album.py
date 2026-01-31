class Album:
    def __init__(self, id, title, release_year, artist_id):
        self.id = id
        self.title = title
        self.release_year = release_year
        self.artist_id = artist_id

    def __repr__(self):
        return f"Album({self.id}, {self.title}, {self.release_year}, {self.artist_id})"
    
    def __eq__(self, other):
        return self.__dict__ == self.__dict__
    
    def is_valid(self):
        if self.title == None or self.title == "":
            return False
        if self.release_year == None or self.release_year == "":
            return False
        if not self.release_year.isdigit():
            return False
        return True 
    
    def generate_errors(self):
        errors = []
        if self.title == None or self.title == "":
            errors.append("Title can't be blank")
        if self.release_year == None or self.release_year == "":
            errors.append("Release date can't be blank")
        if self.release_year is not None:
            if not self.release_year.isdigit() and len(self.release_year) > 0:
                errors.append("Release date cannot be letters")
        if len(errors) == 0:
            return None
        else:
            return ", ".join(errors)