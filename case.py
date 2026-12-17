class Case:
    def __init__(self, case_id, case_type, case_description, case_status, investigator_id):
        self.case_id = case_id
        self.case_type = case_type
        self.case_description = case_description
        self.case_status = case_status
        self.investigator_id = investigator_id

    def display_case(self):
        print("Case ID:", self.case_id)
        print("Case Type:", self.case_type)
        print("Description:", self.case_description)
        print("Status:", self.case_status)
        print("Investigator ID:", self.investigator_id)
        
    def update_status(self, new_status):
        if new_status.lower() in ["open", "under investigation", "closed"]:
            self.case_status = new_status.title()
            print("Case status updated successfully.")
        else:
            print("Invalid case status.")

    def close_case(self):
        if self.case_status == "Closed":
            print("This case is already closed.")
        else:
            self.update_status("Closed")
            print("Investigation case closed.")
