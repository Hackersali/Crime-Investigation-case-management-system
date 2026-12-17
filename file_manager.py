import csv

class FileManager:
    def __init__(self):
        self.file_path = "data/cases.csv"
        #self.file_path = "data/does_not_exist.csv"

    def save_cases(self, cases):
        with open(self.file_path, "w", newline="") as file:
            write = csv.writer(file)
            write.writerow(["Case ID", "Case Type", "Description", "Status", "Investigator ID"])
        
            for case in cases:
                write.writerow([case.case_id, case.case_type, case.case_description, case.case_status, case.investigator_id])

    def load_cases(self):
        try:
            with open(self.file_path, "r", newline="") as file:
                reader = csv.reader(file)

        except FileNotFoundError:
            print("Cases file not found.")

    