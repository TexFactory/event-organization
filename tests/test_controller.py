from domain.validator import PersonValidator, EventValidator
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from controller.PersonController import PersonController
from controller.EventController import EventController


def test_person_controller():
    repo = PersonRepository()
    validator = PersonValidator()
    ctrl = PersonController(repo, validator)

    assert ctrl.get_all_persons() == []

    ctrl.add_person("1234567890123", "Elena")
    persons = ctrl.get_all_persons()
    assert len(persons) == 1
    assert persons[0].get_cnp() == "1234567890123"
    assert persons[0].get_name() == "Elena"

    # Validation failure bubbles up as ValueError and does not save
    try:
        ctrl.add_person("123", "Elena")
        assert False
    except ValueError:
        assert len(ctrl.get_all_persons()) == 1

    # Duplicate CNP bubbles up as ValueError
    try:
        ctrl.add_person("1234567890123", "Another Name")
        assert False
    except ValueError:
        assert len(ctrl.get_all_persons()) == 1


def test_event_controller():
    repo = EventRepository()
    validator = EventValidator()
    ctrl = EventController(repo, validator)

    assert ctrl.get_all_events() == []

    ctrl.add_event(10, "2026-11-25", "14:00", "Hackathon")
    events = ctrl.get_all_events()
    assert len(events) == 1
    assert events[0].get_event_id() == 10
    assert events[0].get_description() == "Hackathon"

    # Validation failure bubbles up as ValueError and does not save
    try:
        ctrl.add_event(-5, "bad-date", "99:99", "")
        assert False
    except ValueError:
        assert len(ctrl.get_all_events()) == 1

    # Duplicate event ID bubbles up as ValueError
    try:
        ctrl.add_event(10, "2026-12-01", "10:00", "Other")
        assert False
    except ValueError:
        assert len(ctrl.get_all_events()) == 1


def run_controller_tests():
    test_person_controller()
    test_event_controller()