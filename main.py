from domain.validator import PersonValidator, EventValidator , RegistrationValidator
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from repository.RegistrationRepo import *
from controller.PersonController import PersonController
from controller.EventController import EventController
from controller.RegistrationController import RegistrationController
from ui.console import ConsoleUI


def main():
    mode = input("Choose storage mode (1 - Memory, 2 - File): ").strip()
    if mode == "2":
        reg_repo = RegistrationFile("registrations.txt")
    else:
        reg_repo = RegistrationRepo()

    person_repo = PersonRepository()
    event_repo = EventRepository()

    person_validator = PersonValidator()
    event_validator = EventValidator()
    reg_validator=RegistrationValidator ()

    person_controller = PersonController(person_repo, person_validator, reg_repo)
    event_controller = EventController(event_repo, event_validator, reg_repo)
    reg_contoller = RegistrationController(person_repo, event_repo, reg_repo, reg_validator)

    ui = ConsoleUI(person_controller, event_controller, reg_contoller)
    ui.run()


if __name__ == "__main__":
    main()