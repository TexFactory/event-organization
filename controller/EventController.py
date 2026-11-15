from domain.entities import Event


class EventController:
    """Coordinates business operations and validation for Event entities."""

    def __init__(self, event_repo, event_validator):
        """
        Initializes EventController with a repository and a validator.
        :param event_repo: EventRepository instance
        :param event_validator: EventValidator instance
        """
        self.__repo = event_repo
        self.__validator = event_validator

    def add_event(self, event_id, date, time, description):
        """
        Creates, validates, and stores a new Event.
        :param event_id: positive integer ID
        :param date: date string in YYYY-MM-DD format
        :param time: time string in HH:MM format
        :param description: event description string
        :raises ValueError: if validation fails or event ID already exists
        """
        event = Event(event_id, date, time, description)
        self.__validator.validate(event)
        self.__repo.add(event)

    def get_all_events(self):
        """
        Returns all stored events.
        :return: list of Event instances
        """
        return self.__repo.get_all()