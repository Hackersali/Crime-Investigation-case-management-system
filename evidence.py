class Evidence:
    def __init__(self, evidence_id, description, case_id):
        self.evidence_id = evidence_id
        self.description = description
        self.case_id = case_id

    def display_evidence(self):
        print("Evidence ID:", self.evidence_id)
        print("Description:", self.description)
        print("Case ID:", self.case_id)

    def update_description(self, new_description):
        self.description = new_description
        print("Evidence description updated successfully.")

    def update_case_id(self, new_case_id):
        self.case_id = new_case_id
        print("Evidence case ID updated successfully.")

    def get_evidence_id(self):
        return self.evidence_id