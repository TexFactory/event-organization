from domain.validator import PersonValidator, EventValidator
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from controller.PersonController import PersonController
from controller.EventController import EventController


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


def run_controller_tests():
    test_person_controller_initial_state()
    test_person_controller_add_valid()
    test_person_controller_add_invalid()
    test_person_controller_add_duplicate()

    test_event_controller_initial_state()
    test_event_controller_add_valid()
    test_event_controller_add_invalid()
    test_event_controller_add_duplicate()