from case import Case


class CaseManager:
    def __init__(self):
        self.cases = []

    def add_case(self, case_id, case_type, case_description, case_status, investigator_id):
        for case in self.cases:
            if case.case_id == case_id:
                print("A case with this ID already exists.")
                return

        new_case = Case(case_id, case_type, case_description, case_status, investigator_id)
        self.cases.append(new_case)
        print("Case added successfully!")

    def display_cases(self):
        for case in self.cases:
            case.display_case()

    def search_case(self, case_id):
        for case in self.cases:
            if case.case_id == case_id:
                return case
        return None

    #def search_case(self, case_id):
    #    for case in self.cases:
    #        if case.case_id == case_id:
    #            case.display_case()
    #            return

    #    print("Case not found.")
    
    def update_case_status(self, case_id, new_status):
        case = self.search_case(case_id)

        if case is None:
            print("Case not found.")
        else:
            case.update_status(new_status)

    def close_case(self, case_id):
        case = self.search_case(case_id)

        if case is None:
            print("Case not found.")
        else:
            case.close_case()

    def count_cases(self):
        print("Total cases:", len(self.cases))

    def remove_case(self, case_id):
        case = self.search_case(case_id)

        if case is None:
            print("Case not found.")
        else:
            self.cases.remove(case)
            print("Case removed successfully.")

    def assign_investigator(self, case_id, investigator_id):
        case = self.search_case(case_id)

        if case is None:
            print("Case not found.")
        else:
            case.investigator_id = investigator_id
            print("Investigator assigned successfully.")

