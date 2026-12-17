class Suspect:
    def __init__(self, suspect_id, name, case_id):
        self.suspect_id = suspect_id
        self.name = name
        self.case_id = case_id

    def display_suspect(self):
        print("Suspect ID:", self.suspect_id)
        print("Name:", self.name)
        print("Case ID:", self.case_id)    

    def update_name(self, new_name):
        self.name = new_name
        print("Suspect name updated successfully.")

    def update_case_id(self, new_case_id):
        self.case_id = new_case_id
        print("Suspect case ID updated successfully.")

    def get_suspect_id(self):
        return self.suspect_id