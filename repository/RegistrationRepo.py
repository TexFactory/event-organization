from domain.entities import Registration

class RegistrationRepo:
    """In-memory repository for storing and managing Registration entities."""

    def __init__(self):
        self.__registrations = {}

    def get_all(self):
        """
        Returns a list of all stored registrations.
        :return: list of Registration instances
        """
        return list(self.__registrations.values())

    def add(self, registration):
        """
        Adds a new registration to the repository.
        :param registration: Registration instance to store
        :raises ValueError: if the person is already registered for that event
        """
        key = (registration.get_cnp(), registration.get_event_id())
        if key in self.__registrations:
            raise ValueError(f"Person {key[0]} is already registered for event {key[1]}.")
        self.__registrations[key] = registration

    def find(self, cnp, event_id):
        """
        Finds and returns a registration by (cnp, event_id).
        :param cnp: 13-digit CNP string
        :param event_id: integer event ID
        :return: matching Registration instance
        :raises ValueError: if no such registration exists
        """
        key = (cnp, event_id)
        if key not in self.__registrations:
            raise ValueError(f"Registration for person {cnp} at event {event_id} was not found.")
        return self.__registrations[key]

    def delete(self, cnp, event_id):
        """
        Deletes a registration by (cnp, event_id).
        :param cnp: 13-digit CNP string
        :param event_id: integer event ID
        :raises ValueError: if no such registration exists
        """
        key = (cnp, event_id)
        if key not in self.__registrations:
            raise ValueError(f"Registration for person {cnp} at event {event_id} was not found.")
        del self.__registrations[key]

    def delete_by_cnp(self, cnp):
        """Removes all registrations belonging to the given CNP."""
        keys_to_remove = [key for key in self.__registrations if key[0] == cnp]
        for key in keys_to_remove:
            del self.__registrations[key]

    def delete_by_event_id(self, event_id):
        """Removes all registrations belonging to the given event_id."""
        keys_to_remove = [key for key in self.__registrations if key[1] == event_id]
        for key in keys_to_remove:
            del self.__registrations[key]
    def __len__(self):
        """Returns the total number of stored registrations."""
        return len(self.__registrations)


    def find_by_cnp(self, cnp):
        """Finds all registrations belonging to the given CNP."""
        keys_to_return = [key[1] for key in self.__registrations if key[0] == cnp]
        return keys_to_return

    def find_by_event_id(self, event_id):
        """Finds all registrations belonging to the given event_id."""
        keys_to_return = [key[0] for key in self.__registrations if key[1] == event_id]
        return keys_to_return


class RegistrationFile(RegistrationRepo):
    def __init__(self, filename):
        super().__init__()
        self.__filename = filename
        self.__load_from_file()

    def __load_from_file(self):
        try:
            with open(self.__filename, "r") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    cnp, event_id, reg_date = [part.strip() for part in line.split(",")]
                    super().add(Registration(cnp, int(event_id), reg_date))
        except IOError as err:
            raise IOError("file error!") from err


    def __save_to_file(self):
        try:
            with open(self.__filename,"w") as file:
                for part in self.get_all():
                    file.write(f"{part.get_cnp()},{part.get_event_id()},{part.get_registration_date()}\n")
        except IOError as err:
            raise IOError("file error!") from err



    def add(self, registration):
        super().add(registration)
        self.__save_to_file()

    def delete(self, cnp, event_id):
        super().delete(cnp, event_id)
        self.__save_to_file()

    def delete_by_cnp(self, cnp):
        super().delete_by_cnp(cnp)
        self.__save_to_file()

    def delete_by_event_id(self, event_id):
        super().delete_by_event_id(event_id)
        self.__save_to_file()

