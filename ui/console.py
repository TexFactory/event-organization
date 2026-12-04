class ConsoleUI:
    """Console user interface for the Event Organization application."""

    def __init__(self, person_controller, event_controller, registration_controller):
        self.__person_controller = person_controller
        self.__event_controller = event_controller
        self.__registration_controller = registration_controller


    def _print_menu(self):
        print("\n--- Event Organization (Iteration 1) ---")
        print("1. Add person")
        print("2. Show all persons")
        print("3. Add event")
        print("4. Show all events")
        print("5. Find person")
        print("6. Find event")
        print("7. Delete person")
        print("8. Modify person")
        print("9. Delete event")
        print("10. Modify event")
        print("11. Register person for event")
        print("12. Show all registrations")
        print("13. Delete registration")
        print("14. List events for person")
        print("15. Top 3 persons participating in the most events")
        print("16. Top 20% events by persons")
        print("0. Exit")

    def _ui_add_person(self):
        cnp = input("Enter CNP (13 digits): ").strip()
        name = input("Enter name: ").strip()
        self.__person_controller.add_person(cnp, name)
        print("Person added successfully.")

    def _ui_show_persons(self):
        persons = self.__person_controller.get_all_persons()
        if not persons:
            print("No persons registered.")
            return
        for p in persons:
            print(p)

    def _ui_add_event(self):
        event_id = int(input("Enter event ID (positive integer): ").strip())
        date = input("Enter date (YYYY-MM-DD): ").strip()
        time = input("Enter time (HH:MM): ").strip()
        description = input("Enter description: ").strip()
        self.__event_controller.add_event(event_id, date, time, description)
        print("Event added successfully.")

    def _ui_show_events(self):
        events = self.__event_controller.get_all_events()
        if not events:
            print("No events registered.")
            return
        for e in events:
            print(e)

    def _ui_find_person(self):
        cnp = input("Enter CNP (13 digits): ").strip()
        print(self.__person_controller.find_person(cnp))
    def _ui_find_event(self):
        event_id = int(input("Enter event ID (positive integer): ").strip())
        print(self.__event_controller.find_event(event_id))

    def _ui_delete_person(self):
        cnp = input("Enter CNP (13 digits): ").strip()
        self.__person_controller.delete(cnp)
        print("Person deleted \n")

    def _ui_modify_person(self):
        cnp = input("Enter CNP (13 digits): ").strip()
        name = input("Enter name: ").strip()
        self.__person_controller.modify(cnp,name)
        print("Person modified \n")

    def _ui_delete_event(self):
        event_id = int(input("Enter event ID (positive integer): ").strip())
        self.__event_controller.delete(event_id)
        print("Event deleted \n")

    def _ui_modify_event(self):
        event_id = int(input("Enter event ID (positive integer): ").strip())
        date = input("Enter date (YYYY-MM-DD): ").strip()
        time = input("Enter time (HH:MM): ").strip()
        description = input("Enter description: ").strip()
        self.__event_controller.modify(event_id,date,time,description)
        print("Event modified \n")

    def _ui_register_person_to_event(self):
        cnp = input("Enter CNP (13 digits): ").strip()
        event_id = int(input("Enter event ID (positive integer): ").strip())
        registration_date = input("Enter registration date (YYYY-MM-DD): ").strip()
        self.__registration_controller.add_registration(cnp, event_id, registration_date)
        print("Person registered for event successfully.")

    def _ui_show_registrations(self):
        registrations = self.__registration_controller.get_all_registrations()
        if not registrations:
            print("No registrations found.")
            return
        for reg in registrations:
            print(reg)

    def _ui_delete_registration(self):
        cnp = input("Enter CNP (13 digits): ").strip()
        event_id = int(input("Enter event ID (positive integer): ").strip())
        self.__registration_controller.delete_registration(cnp, event_id)
        print("Registration deleted")

    def _ui_list_events_for_person(self):
        method=input("List event:\n 1.alphabethical\n 2.by date \n :")
        cnp = input("Enter CNP (13 digits): ").strip()
        if method=="1":
            sorted_events=self.__registration_controller.list_events_alphabetically(cnp)
            for event in sorted_events:
                print(event)
        if method=="2":
            sorted_events = self.__registration_controller.list_events_by_date(cnp)
            for event in sorted_events:
                print(event)

    def top_3(self):
        people=self.__registration_controller.top_3_persons()
        if not people:
            print("No persons found.")
            return
        for person,count in people:
            print(f"{person} | count= {count}")

    def top_20(self):
        events=self.__registration_controller.top_20_events()
        if not events:
            print('No events found')
            return
        for descrption,count in events:
            print(f"descrption: {descrption}| count: {count}")

    def run(self):
        while True:
            self._print_menu()
            choice = input("Choose an option: ").strip()
            try:
                if choice == "1":
                    self._ui_add_person()
                elif choice == "2":
                    self._ui_show_persons()
                elif choice == "3":
                    self._ui_add_event()
                elif choice == "4":
                    self._ui_show_events()
                elif choice=="5":
                    self._ui_find_person()
                elif choice=="6":
                    self._ui_find_event()
                elif choice=="7":
                    self._ui_delete_person()
                elif choice=="8":
                    self._ui_modify_person()
                elif choice=="10":
                    self._ui_modify_event()
                elif choice=="9":
                    self._ui_delete_event()
                elif choice == "11":
                    self._ui_register_person_to_event()
                elif choice == "12":
                    self._ui_show_registrations()
                elif choice== "13":
                    self._ui_delete_registration()
                elif choice== "14":
                    self._ui_list_events_for_person()
                elif choice== "15":
                    self.top_3()
                elif choice=="16":
                    self.top_20()
                elif choice == "0":
                    print("Goodbye!")
                    break
                else:
                    print("Invalid option. Please try again.")
            except ValueError as err:
                print(f"Error:\n{err}")