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

    def __len__(self):
        """Returns the total number of stored registrations."""
        return len(self.__registrations)