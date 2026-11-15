class ConsoleUI:
    """Console user interface for the Event Organization application."""

    def __init__(self, person_controller, event_controller):
        self.__person_controller = person_controller
        self.__event_controller = event_controller

    def _print_menu(self):
        print("\n--- Event Organization (Iteration 1) ---")
        print("1. Add person")
        print("2. Show all persons")
        print("3. Add event")
        print("4. Show all events")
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
                elif choice == "0":
                    print("Goodbye!")
                    break
                else:
                    print("Invalid option. Please try again.")
            except ValueError as err:
                print(f"Error:\n{err}")