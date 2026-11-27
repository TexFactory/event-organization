from domain.entities import Registration


class RegistrationController:
    """Coordinates business operations and validation for Registration entities."""

    def __init__(self, person_repo, event_repo, registration_repo, registration_validator):
        """
        Initializes RegistrationController with person, event, and registration repositories and a validator.
        :param person_repo: PersonRepository instance
        :param event_repo: EventRepository instance
        :param registration_repo: RegistrationRepo instance
        :param registration_validator: RegistrationValidator instance
        """
        self.__person_repo = person_repo
        self.__event_repo = event_repo
        self.__repo = registration_repo
        self.__validator = registration_validator

    def add_registration(self, cnp, event_id, registration_date):
        """
        Validates and registers an existing person for an existing event on a given date.
        :param cnp: 13-digit CNP string
        :param event_id: positive integer event ID
        :param registration_date: date string in YYYY-MM-DD format
        :raises ValueError: if person/event does not exist, validation fails, or duplicate registration
        """
        self.__person_repo.find(cnp)
        self.__event_repo.find(event_id)

        registration = Registration(cnp, event_id, registration_date)
        self.__validator.validate(registration)
        self.__repo.add(registration)

    def get_all_registrations(self):
        """
        Returns all stored registrations.
        :return: list of Registration instances
        """
        return self.__repo.get_all()

    def delete_registration(self, cnp, event_id):
        """
        Deletes an existing registration for a person and an event.
        :param cnp: 13-digit CNP string
        :param event_id: positive integer event ID
        :raises ValueError: if the registration does not exist
        """
        self.__repo.delete(cnp, event_id)