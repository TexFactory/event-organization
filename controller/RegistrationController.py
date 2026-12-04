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

    def get_events_for_person(self,cnp):
        return self.__repo.find_by_cnp(cnp)

    def get_persons_for_event(self,event_id):
        return self.__repo.find_by_event_id(event_id)

    def list_events_alphabetically(self,cnp):
        events_id=self.get_events_for_person(cnp)
        event_descrption=[]
        for event in events_id:
            event=self.__event_repo.find(event)
            descrption=event.get_description()
            event_descrption.append((event, descrption))

        def get_event_descrption(item):
            return item[1]

        sorted_events=sorted(event_descrption,key=get_event_descrption)

        return[key[0] for key in sorted_events]


    def list_events_by_date(self,cnp):
        events_id=self.get_events_for_person(cnp)
        event_date=[]
        for event in events_id:
            event = self.__event_repo.find(event)
            date=event.get_date()
            event_date.append((event, date))

        def get_event_date(item):
            return item[1]

        sorted_events=sorted(event_date,key=get_event_date)
        return[event[0] for event in sorted_events]

    def top_3_persons(self):
        events_per_person={}
        for person in self.__person_repo:
            cnp=person.get_cnp()
            try:
                events_per_person[cnp]=len(self.get_events_for_person(cnp))
            except ValueError:
                events_per_person[cnp]=0

        def get_events(item):
            return item[1]

        sorted_items = sorted(events_per_person.items(), key=get_events, reverse=True)[:3]
        return [(self.__person_repo.find(cnp), count) for cnp, count in sorted_items]

    def top_20_events(self):
        persons_per_event={}
        count=0
        for event in self.__event_repo:
            event_id=event.get_event_id()
            try:
                persons_per_event[event_id]=len(self.get_persons_for_event(event_id))
            except ValueError:
                persons_per_event[event_id]=0
            finally:
                count+=1
        twenty_percent=count//5+1
        def get_persons(item):
            return item[1]

        sorted_items=sorted(
            persons_per_event.items(),
            key=get_persons,
            reverse=True
        )[:twenty_percent]

        return [(self.__event_repo.find(event_id).get_description(), count) for event_id, count in sorted_items]
