class DataOrganizer:
    def __init__(self):
        self.data = []

    def add_record(self, name, age, email, score):
        record = {
            "Name": name,
            "Age": age,
            "Email": email,
            "Score": score
        }
        self.data.append(record)