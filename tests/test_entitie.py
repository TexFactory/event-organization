from domain.entities import Person, Event
from domain.validator import PersonValidator, EventValidator


def test_person_entity():
    p1 = Person("1234567890123", "Ana Pop")
    assert p1.get_cnp() == "1234567890123"
    assert p1.get_name() == "Ana Pop"
    assert str(p1) == "CNP: 1234567890123 | Name: Ana Pop"

    p1.set_name("Ana Ionescu")
    assert p1.get_name() == "Ana Ionescu"

    p2 = Person("1234567890123", "Different Name")
    p3 = Person("9876543210987", "Ana Ionescu")
    assert p1 == p2
    assert p1 != p3
    assert p1 != "1234567890123"


def test_event_entity():
    e1 = Event(1, "2026-11-20", "18:30", "Concert")
    assert e1.get_event_id() == 1
    assert e1.get_date() == "2026-11-20"
    assert e1.get_time() == "18:30"
    assert e1.get_description() == "Concert"
    assert str(e1) == "ID: 1 | 2026-11-20 18:30 | Concert"

    e1.set_date("2026-12-01")
    e1.set_time("20:00")
    e1.set_description("Gala")
    assert e1.get_date() == "2026-12-01"
    assert e1.get_time() == "20:00"
    assert e1.get_description() == "Gala"

    e2 = Event(1, "2026-01-01", "10:00", "Other")
    e3 = Event(2, "2026-12-01", "20:00", "Gala")
    assert e1 == e2
    assert e1 != e3
    assert e1 != 1


def test_person_validator():
    validator = PersonValidator()

    # Valid person
    validator.validate(Person("1234567890123", "Ion Popescu"))

    # Invalid CNP (too short)
    try:
        validator.validate(Person("123", "Ion Popescu"))
        assert False
    except ValueError as err:
        assert "13 digits" in str(err)

    # Invalid CNP (non-digits)
    try:
        validator.validate(Person("123456789012a", "Ion Popescu"))
        assert False
    except ValueError as err:
        assert "13 digits" in str(err)

    # Invalid name (blank)
    try:
        validator.validate(Person("1234567890123", "   "))
        assert False
    except ValueError as err:
        assert "empty" in str(err)

    # Multiple errors at once
    try:
        validator.validate(Person("12", ""))
        assert False
    except ValueError as err:
        msg = str(err)
        assert "13 digits" in msg and "empty" in msg


def test_event_validator():
    validator = EventValidator()

    # Valid event
    validator.validate(Event(1, "2026-11-20", "18:30", "Tech Talk"))

    # Invalid ID (<= 0)
    try:
        validator.validate(Event(0, "2026-11-20", "18:30", "Tech Talk"))
        assert False
    except ValueError as err:
        assert "positive integer" in str(err)

    # Invalid date format / impossible calendar date
    try:
        validator.validate(Event(1, "2026-02-30", "18:30", "Tech Talk"))
        assert False
    except ValueError as err:
        assert "YYYY-MM-DD" in str(err)

    # Invalid time format / out-of-range hour
    try:
        validator.validate(Event(1, "2026-11-20", "25:00", "Tech Talk"))
        assert False
    except ValueError as err:
        assert "HH:MM" in str(err)

    # Invalid description (empty)
    try:
        validator.validate(Event(1, "2026-11-20", "18:30", "   "))
        assert False
    except ValueError as err:
        assert "empty" in str(err)


def run_domain_tests():
    test_person_entity()
    test_event_entity()
    test_person_validator()
    test_event_validator()