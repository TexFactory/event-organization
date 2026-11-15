from domain.validator import PersonValidator, EventValidator
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from controller.PersonController import PersonController
from controller.EventController import EventController
from ui.console import ConsoleUI


def main():
    person_repo = PersonRepository()
    event_repo = EventRepository()

    person_validator = PersonValidator()
    event_validator = EventValidator()

    person_controller = PersonController(person_repo, person_validator)
    event_controller = EventController(event_repo, event_validator)

    ui = ConsoleUI(person_controller, event_controller)
    ui.run()


if __name__ == "__main__":
    main()