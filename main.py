from case import Case
from file_manager import FileManager
from case_manager import CaseManager
from investigator import Investigator
from suspect import Suspect
from evidence import Evidence

# INVESTIGATORS AVAILABLE
from investigator import investigator1
from investigator import investigator2
from investigator import investigator3

manager = CaseManager()
file_manager = FileManager()

#INVESTIGATORS
# The available investigators at the moment.
investigator1.display_investigator()
investigator2.display_investigator()
investigator3.display_investigator()



# investigator1.update_department("Cybercrime")
# investigator1.update_name("James Smith")

# print(investigator1.get_investigator_id())

#manager.search_case(1001).display_case()

#SUSPECTS
# suspect1 = Suspect(201, "Michael Brown", 1001)
# suspect2 = Suspect(202, "James Wilson", 1002)

# suspects = [suspect1, suspect2]

# for suspect in suspects:
#     suspect.display_suspect()
# suspect1.display_suspect()

# suspect1.update_name("James Brown")
# suspect1.update_case_id(1002)

# suspect1.display_suspect()

#EVIDENCE
# evidence1 = Evidence(301, "Security camera footage", 1001)
# evidence2 = Evidence(302, "Fingerprint sample", 1002)

# evidence_list = [evidence1, evidence2]

# for evidence in evidence_list:
#     evidence.display_evidence()

# evidence1.display_evidence()

# evidence1.update_description("Security footage from the bank")
# evidence1.update_case_id(1002)

# evidence1.display_evidence()


#CASE MANAGEMENT

# manager.add_case(1001, "Theft", "Stolen products", "Open", 101)

# manager.add_case(1002, "Robbery", "Robbery at a bank", "Open", 102)

#manager.add_case(1001, "Fraud", "Online fraud", "Open", 103)

# result = manager.search_case(999)

# if result is None:
#    print("Case not found.")
# else:
#    result.display_case()

# manager.update_case_status(1002, "Under Investigation")
# manager.assign_investigator(1001, 102)
# manager.display_cases()


# manager.close_case(1001)
# manager.display_cases()

# manager.close_case(1001)
# manager.display_cases()

# manager.count_cases()
# manager.search_case(999)

#FILE MANAGER
#file_manager.save_cases(manager.cases)
#file_manager.load_cases()