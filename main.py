from domain.validator import PersonValidator, EventValidator , RegistarationValidator
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from repository.RegistrationRepo import RegistrationRepo
from controller.PersonController import PersonController
from controller.EventController import EventController
from controller.RegistrationController import RegistrationController
from ui.console import ConsoleUI


def main():
    person_repo = PersonRepository()
    event_repo = EventRepository()
    reg_repo = RegistrationRepo()

    person_validator = PersonValidator()
    event_validator = EventValidator()
    reg_validator=RegistarationValidator()

    person_controller = PersonController(person_repo, person_validator)
    event_controller = EventController(event_repo, event_validator)
    reg_contoller = RegistrationController(person_repo, event_repo, reg_repo, reg_validator)

    ui = ConsoleUI(person_controller, event_controller, reg_contoller)
    ui.run()


if __name__ == "__main__":
    main()