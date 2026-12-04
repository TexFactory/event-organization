

class EventRepository:
    """In-memory repository for storing and managing Event entities."""

    def __init__(self):
        """Initializes an empty dictionary of events keyed by event ID."""
        self.__events = {}

    def add(self, event):
        """
        Adds a new event to the repository.
        :param event: Event instance to store
        :raises ValueError: if an event with the same ID already exists
        """
        event_id = event.get_event_id()
        if event_id in self.__events:
            raise ValueError(f"Event with ID {event_id} already exists.")
        self.__events[event_id] = event

    def find(self, event_id):
        """
        Finds and returns an event by ID.
        :param event_id: integer event ID
        :return: matching Event instance
        :raises ValueError: if no event with the given ID exists
        """
        if event_id not in self.__events:
            raise ValueError(f"Event with ID {event_id} was not found.")
        return self.__events[event_id]

    def get_all(self):
        """
        Returns a list of all stored events.
        :return: list of Event instances
        """
        return list(self.__events.values())

    def __len__(self):
        """Returns the total number of stored events."""
        return len(self.__events)

    def delete(self, event_id):
        if not event_id in self.__events:
            raise ValueError("Event not found.")
        del self.__events[event_id]

    def modify(self,event_id,date,time,description):
        if not event_id in self.__events:
            raise ValueError("Event not found.")
        self.__events[event_id].set_date(date)
        self.__events[event_id].set_time(time)
        self.__events[event_id].set_description(description)

    def __iter__(self):
        return iter(self.__events.values())