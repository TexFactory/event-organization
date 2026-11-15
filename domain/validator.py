from domain.entities import Person, Event
from datetime import datetime

class PersonValidator:
    def validate(self, person: Person):
        """
        Validates a Person's CNP and name.
        :param person: Person instance to validate
        :raises ValidationError: if CNP is not 13 digits or name is empty
        """
        errors = []
        if not person.get_cnp().isdigit() or len(person.get_cnp()) != 13:
            errors.append("CNP must consist of exactly 13 digits.")
        if not person.get_name().strip():
            errors.append("Person name cannot be empty.")
        if errors:
            raise ValueError("\n".join(errors))

class EventValidator:
    def validate(self,event: Event):
        """
                Validates an Event's ID, date, time, and description.
                :param event: Event instance to validate
                :raises ValidationError: if any field violates domain rules
        """
        errors = []
        if event.get_event_id() <= 0:
            errors.append("Event ID must be a positive integer.")
        try:
            datetime.strptime(event.get_date(), "%Y-%m-%d")
        except ValueError:
            errors.append("Date must follow YYYY-MM-DD format.")
        try:
            datetime.strptime(event.get_time(), "%H:%M")
        except ValueError:
            errors.append("Time must follow HH:MM (24-hour) format.")
        if not event.get_description().strip():
            errors.append("Event description cannot be empty.")
        if errors:
            raise ValueError("\n".join(errors))