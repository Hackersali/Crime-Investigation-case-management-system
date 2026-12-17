class Investigator:
    def __init__(self, investigator_id, name, department):
        self.investigator_id = investigator_id
        self.name = name
        self.department = department

    def display_investigator(self):
        print("Investigator ID:", self.investigator_id)
        print("Name:", self.name)
        print("Department:", self.department)

    def update_department(self, new_department):
        self.department = new_department
        print("Department updated successfully.")

    def update_name(self, new_name):
        self.name = new_name
        print("Investigator name updated successfully.")

    def get_investigator_id(self):
        return self.investigator_id


investigator1 = Investigator(101, "John Smith", "Homicide")
investigator2 = Investigator(102, "Sarah Johnson", "Cybercrime")
investigator3 = Investigator(103, "David Brown", "Robbery")