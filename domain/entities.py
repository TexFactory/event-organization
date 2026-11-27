class Person:
    """Represents a person identified by a unique CNP."""
    def __init__(self,cnp,name):
        self.__cnp=cnp
        self.__name=name
    def get_cnp(self):
        return self.__cnp
    def get_name(self):
        return self.__name
    def set_name(self, name):
        self.__name=name

    def __eq__(self, other) -> bool:
        """Checks equality based on CNP."""
        if not isinstance(other, Person):
            return False
        return self.__cnp == other.__cnp

    def __str__(self):
        return f"CNP: {self.__cnp} | Name: {self.__name}"


class Event:
    """Represents an organized event identified by a unique integer ID."""

    def __init__(self, event_id, date, time, description):
        self.__event_id = event_id
        self.__date = date
        self.__time = time
        self.__description = description

    def get_event_id(self):
        return self.__event_id

    def get_date(self):
        return self.__date

    def get_time(self):
        return self.__time

    def get_description(self):
        return self.__description

    def set_date(self, date):
        self.__date = date

    def set_time(self, time):
        self.__time = time

    def set_description(self, description):
        self.__description = description

    def __eq__(self, other):
        """Checks equality based on event ID."""
        if not isinstance(other, Event):
            return False
        return self.__event_id == other.__event_id

    def __str__(self):
        return f"ID: {self.__event_id} | {self.__date} {self.__time} | {self.__description}"


class Registration:
    def __init__(self,cnp,event_id,registration_date):
        self.__cnp=cnp
        self.__event_id=event_id
        self.__registration_date=registration_date

    def get_cnp(self):
        return self.__cnp

    def get_event_id(self):
        return self.__event_id

    def get_registration_date(self):
        return self.__registration_date

    def __eq__(self, other):
        if not isinstance(other, Registration):
            return False
        return self.__cnp == other.__cnp and self.__event_id == other.__event_id

    def __str__(self):
        return f"CNP: {self.__cnp} -> Event ID: {self.__event_id} (Registered on: {self.__registration_date})"
