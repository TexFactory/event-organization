from datetime import date
from domain.validator import PersonValidator, EventValidator, RegistrationValidator
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from repository.RegistrationRepo import RegistrationRepo
from controller.PersonController import PersonController
from controller.EventController import EventController
from controller.RegistrationController import RegistrationController


# --- Person Controller Tests ---

def test_person_controller_initial_state():
    ctrl = PersonController(PersonRepository(), PersonValidator())
    assert ctrl.get_all_persons() == []


def test_person_controller_add_valid():
    ctrl = PersonController(PersonRepository(), PersonValidator())
    ctrl.add_person("1234567890123", "Elena")

    persons = ctrl.get_all_persons()
    assert len(persons) == 1
    assert persons[0].get_cnp() == "1234567890123"
    assert persons[0].get_name() == "Elena"


def test_person_controller_add_invalid():
    ctrl = PersonController(PersonRepository(), PersonValidator())
    ctrl.add_person("1234567890123", "Elena")

    try:
        ctrl.add_person("123", "Elena")
        assert False
    except ValueError:
        assert len(ctrl.get_all_persons()) == 1


def test_person_controller_add_duplicate():
    ctrl = PersonController(PersonRepository(), PersonValidator())
    ctrl.add_person("1234567890123", "Elena")

    try:
        ctrl.add_person("1234567890123", "Another Name")
        assert False
    except ValueError:
        assert len(ctrl.get_all_persons()) == 1


# --- Event Controller Tests ---

def test_event_controller_initial_state():
    ctrl = EventController(EventRepository(), EventValidator())
    assert ctrl.get_all_events() == []


def test_event_controller_add_valid():
    ctrl = EventController(EventRepository(), EventValidator())
    ctrl.add_event(10, "2026-11-25", "14:00", "Hackathon")

    events = ctrl.get_all_events()
    assert len(events) == 1
    assert events[0].get_event_id() == 10
    assert events[0].get_description() == "Hackathon"


def test_event_controller_add_invalid():
    ctrl = EventController(EventRepository(), EventValidator())
    ctrl.add_event(10, "2026-11-25", "14:00", "Hackathon")

    try:
        ctrl.add_event(-5, "bad-date", "99:99", "")
        assert False
    except ValueError:
        assert len(ctrl.get_all_events()) == 1


def test_event_controller_add_duplicate():
    ctrl = EventController(EventRepository(), EventValidator())
    ctrl.add_event(10, "2026-11-25", "14:00", "Hackathon")

    try:
        ctrl.add_event(10, "2026-12-01", "10:00", "Other")
        assert False
    except ValueError:
        assert len(ctrl.get_all_events()) == 1


# --- Registration Controller & Cascading Delete Tests ---

def _setup_registration_controllers():
    person_repo = PersonRepository()
    event_repo = EventRepository()
    reg_repo = RegistrationRepo()

    person_ctrl = PersonController(person_repo, PersonValidator(), reg_repo)
    event_ctrl = EventController(event_repo, EventValidator(), reg_repo)
    reg_ctrl = RegistrationController(person_repo, event_repo, reg_repo, RegistrationValidator())
    return person_ctrl, event_ctrl, reg_ctrl


def test_registration_controller_initial_state():
    _, _, reg_ctrl = _setup_registration_controllers()
    assert reg_ctrl.get_all_registrations() == []


def test_registration_controller_add_valid_auto_date():
    person_ctrl, event_ctrl, reg_ctrl = _setup_registration_controllers()
    person_ctrl.add_person("1234567890123", "Elena")
    event_ctrl.add_event(10, "2026-12-15", "14:00", "Hackathon")

    reg_ctrl.add_registration("1234567890123", 10)
    regs = reg_ctrl.get_all_registrations()
    assert len(regs) == 1
    assert regs[0].get_cnp() == "1234567890123"
    assert regs[0].get_event_id() == 10
    assert regs[0].get_registration_date() == date.today().strftime("%Y-%m-%d")


def test_registration_controller_missing_person_or_event():
    person_ctrl, event_ctrl, reg_ctrl = _setup_registration_controllers()
    person_ctrl.add_person("1234567890123", "Elena")
    event_ctrl.add_event(10, "2026-12-15", "14:00", "Hackathon")

    # Missing person
    try:
        reg_ctrl.add_registration("9999999999999", 10)
        assert False
    except ValueError:
        assert len(reg_ctrl.get_all_registrations()) == 0

    # Missing event
    try:
        reg_ctrl.add_registration("1234567890123", 99)
        assert False
    except ValueError:
        assert len(reg_ctrl.get_all_registrations()) == 0


def test_registration_controller_duplicate_and_delete():
    person_ctrl, event_ctrl, reg_ctrl = _setup_registration_controllers()
    person_ctrl.add_person("1234567890123", "Elena")
    event_ctrl.add_event(10, "2026-12-15", "14:00", "Hackathon")

    reg_ctrl.add_registration("1234567890123", 10)
    try:
        reg_ctrl.add_registration("1234567890123", 10)
        assert False
    except ValueError:
        assert len(reg_ctrl.get_all_registrations()) == 1

    reg_ctrl.delete_registration(("1234567890123", 10))
    assert len(reg_ctrl.get_all_registrations()) == 0


def test_cascading_deletes_on_person_and_event():
    person_ctrl, event_ctrl, reg_ctrl = _setup_registration_controllers()
    person_ctrl.add_person("1234567890123", "Elena")
    person_ctrl.add_person("9876543210987", "Mihai")
    event_ctrl.add_event(10, "2026-12-15", "14:00", "Hackathon")
    event_ctrl.add_event(20, "2026-12-20", "18:00", "Concert")

    reg_ctrl.add_registration("1234567890123", 10)
    reg_ctrl.add_registration("1234567890123", 20)
    reg_ctrl.add_registration("9876543210987", 10)
    assert len(reg_ctrl.get_all_registrations()) == 3

    # Deleting Elena removes both of her registrations
    person_ctrl.delete_person("1234567890123")
    remaining = reg_ctrl.get_all_registrations()
    assert len(remaining) == 1
    assert remaining[0].get_cnp() == "9876543210987"

    # Deleting event 10 removes Mihai's registration
    event_ctrl.delete_event(10)
    assert len(reg_ctrl.get_all_registrations()) == 0


def run_controller_tests():
    test_person_controller_initial_state()
    test_person_controller_add_valid()
    test_person_controller_add_invalid()
    test_person_controller_add_duplicate()

    test_event_controller_initial_state()
    test_event_controller_add_valid()
    test_event_controller_add_invalid()
    test_event_controller_add_duplicate()

    test_registration_controller_initial_state()
    test_registration_controller_add_valid_auto_date()
    test_registration_controller_missing_person_or_event()
    test_registration_controller_duplicate_and_delete()
    test_cascading_deletes_on_person_and_event()