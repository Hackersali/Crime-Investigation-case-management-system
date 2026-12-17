**CRIME INVESTIGATION CASE MANAGEMENT SYSTEM(CICMS)**

1. **Project Description**

The CICMS is a python application thats designed mainly to help a police department organize and manage criminal investigation cases.

With this system the users will be able to register, search, display, update and remove cases. The system also manages information about investigators, suspects and evidence connected with investigations.

The project was developed using an Object-Oriented Programming (OOP).

2. **Features**

The application has the following features:
- Register new investigation cases.
- Display all registered cases.
- Search for a case using its ID.
- Update the status of an Investigation.
- Close an investigation.
- Remove and add cases.
- Assign different investigators to cases.
- create and manage suspect and evidences.
- Save and read case informations using CSV files.

3. **How to setup the application**

**step1**: Download the project.
**step2**: Open the project folder in Visual Studio Code.
**step3**: Make sure python is installed, at least version (3.14) above.
**step4**: Open the terminal.
**Finalstep**: Run the following command (python main.py).

and you are good to go :).

4. **How to use the system**

To use the system you will use the methods available in main.py. The examples below will show you how to perform the main operations and which methods to use.

4.1 **Creating a new case**

To create a new investigation case, use the following commands:

Example:
manager.add_case (1001, "Theft", "Stolen products", "Open", 101)

This creates a case with specified ID, crime type, description, status and investigator ID.

4.2 **Displaying all cases**

To display all cases registered:

manager.display_cases()

this will allow you to display all the cases that you have registered so far.

4.3 **Searching for a case**

To search for a case using its ID u can run the command:

manager.search_case(1001)

this searches for case 1001 and displays its information if found.

4.4 **Updating a case status**

To update the status of a case:

manager.update_case_status(1001, "Under Investigation")

this will update the investigation status of case 1001.

**Important**

the only available statuses are:
- Open
- Under Investigation
- Closed

4.5 **Closing a case**

To close an Investigation:

manager.close_case(1001)

this will change any investigation statuses to closed.

and of course the system prevents you from closing one thats already closed.

4.6 **Removing a case**

To remove a case:

manager.remove_case(1001)

4.7 **Assigning an investigator**

To assign/change an investigator to a case:

manager.assign_investigator(1001, 102)

4.8 **Counting cases**

If you want to know the total number of cases registered in the system use command:

manager.count_cases()

4.9 **Managing Investigators**

note: there are currently only 3 investigators available in the system, (investigator1, investigator2 and investigator3)


To display a specific investigators information:

investigator1.display_investigator()

To update an investigators department:

investigator1.update_department("cybercrime")

To update an investigators name:

investigator1.update_name("Issufo Mussa")

To retrieve an investigators ID:

investigator1.get_investigator_id()

4.10 **Managing Suspects**

To create a suspect:

Suspect1 = suspect (201, ""Michael Brown", 1001)

To display suspects information:

suspect1.display_suspect()

and the same commands as investigators to retrieve id, update name and update id.

4.11 **Managing Evidence**

To create an evidence record:

Evidence1 = evidence(301, "security camera footage", 1001)

To display its information:

evidence1.display_evidence()

and same commands to retrieve evidence id, update case id and update description.


4.12 **saving and loading cases**

To save all registered cases to the CSV file:

file_manager.save_cases(manager.cases)

To retrieve them:

file_manager.load_cases()

5. **Data storage**

case information is stored in a CSV file located in the data folder.

and the **FileManager class** is the one responsible for saving and retrieving case informations from it.
