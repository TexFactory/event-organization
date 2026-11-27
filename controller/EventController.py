from domain.entities import Event


class EventController:
    """Coordinates business operations and validation for Event entities."""

    def __init__(self, event_repo, event_validator,reg_repo):
        """
        Initializes EventController with a repository and a validator.
        :param event_repo: EventRepository instance
        :param event_validator: EventValidator instance
        """
        self.__repo = event_repo
        self.__validator = event_validator
        self.__reg_repo = reg_repo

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
    def find_event(self,event_id):
        """
        return an event by the specific id
        :param event_id: the id of th event
        :return: an event entity with the specific id
        """
        return self.__repo.find(event_id)

    def modify(self,event_id,date,time,description):
        """
        modifies an existing event in the repo
        :param event_id: the event id
        :param date: the date
        :param time: the time
        :param descrpiton: the descrption

        """
        updated_event = Event(event_id, date, time, description)
        self.__validator.validate(updated_event)
        self.__repo.modify(event_id,date,time,description)

    def delete(self,event_id):
        """
        deletes and existing event
        :param event_id: the event id
        """
        self.__repo.delete(event_id)
        self.__reg_repo.delete_by_event_id(event_id)