class MockUser:
    def __init__(self):
        self.first = "Santiago"
        self.last = "Delgado"
        self.email = "santiago@example.com"
        self.telephone = "mockNumber"


db = MockUser()


def get_user():
    return db


def update_user(first, last, email, telephone):
    db.first = first
    db.last = last
    db.email = email
    db.telephone = telephone
    return db
