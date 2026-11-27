from domain.entities import Person, Event, Registration
from domain.validator import PersonValidator, EventValidator, RegistrationValidator


# --- Person Entity Tests ---

def test_person_creation_and_getters():
    p1 = Person("1234567890123", "Ana Pop")
    assert p1.get_cnp() == "1234567890123"
    assert p1.get_name() == "Ana Pop"
    assert str(p1) == "CNP: 1234567890123 | Name: Ana Pop"


def test_person_setters():
    p1 = Person("1234567890123", "Ana Pop")
    p1.set_name("Ana Ionescu")
    assert p1.get_name() == "Ana Ionescu"


def test_person_equality():
    p1 = Person("1234567890123", "Ana Ionescu")
    p2 = Person("1234567890123", "Different Name")
    p3 = Person("9876543210987", "Ana Ionescu")
    assert p1 == p2
    assert p1 != p3
    assert p1 != "1234567890123"


# --- Event Entity Tests ---

def test_event_creation_and_getters():
    e1 = Event(1, "2026-11-20", "18:30", "Concert")
    assert e1.get_event_id() == 1
    assert e1.get_date() == "2026-11-20"
    assert e1.get_time() == "18:30"
    assert e1.get_description() == "Concert"
    assert str(e1) == "ID: 1 | 2026-11-20 18:30 | Concert"


def test_event_setters():
    e1 = Event(1, "2026-11-20", "18:30", "Concert")
    e1.set_date("2026-12-01")
    e1.set_time("20:00")
    e1.set_description("Gala")
    assert e1.get_date() == "2026-12-01"
    assert e1.get_time() == "20:00"
    assert e1.get_description() == "Gala"


def test_event_equality():
    e1 = Event(1, "2026-12-01", "20:00", "Gala")
    e2 = Event(1, "2026-01-01", "10:00", "Other")
    e3 = Event(2, "2026-12-01", "20:00", "Gala")
    assert e1 == e2
    assert e1 != e3
    assert e1 != 1


# --- Registration Entity Tests ---

def test_registration_creation_and_getters():
    r1 = Registration("1234567890123", 1, "2026-11-27")
    assert r1.get_cnp() == "1234567890123"
    assert r1.get_event_id() == 1
    assert r1.get_registration_date() == "2026-11-27"


def test_registration_equality():
    r1 = Registration("1234567890123", 1, "2026-11-27")
    r2 = Registration("1234567890123", 1, "2026-12-01")
    r3 = Registration("1234567890123", 2, "2026-11-27")
    assert r1 == r2
    assert r1 != r3
    assert r1 != ("1234567890123", 1)


# --- Person Validator Tests ---

def test_person_validator_valid():
    validator = PersonValidator()
    validator.validate(Person("1234567890123", "Ion Popescu"))


def test_person_validator_invalid_cnp_length():
    validator = PersonValidator()
    try:
        validator.validate(Person("123", "Ion Popescu"))
        assert False
    except ValueError as err:
        assert "13 digits" in str(err)


def test_person_validator_invalid_cnp_characters():
    validator = PersonValidator()
    try:
        validator.validate(Person("123456789012a", "Ion Popescu"))
        assert False
    except ValueError as err:
        assert "13 digits" in str(err)


def test_person_validator_blank_name():
    validator = PersonValidator()
    try:
        validator.validate(Person("1234567890123", "   "))
        assert False
    except ValueError as err:
        assert "empty" in str(err)


def test_person_validator_multiple_errors():
    validator = PersonValidator()
    try:
        validator.validate(Person("12", ""))
        assert False
    except ValueError as err:
        msg = str(err)
        assert "13 digits" in msg and "empty" in msg


# --- Event Validator Tests ---

def test_event_validator_valid():
    validator = EventValidator()
    validator.validate(Event(1, "2026-11-20", "18:30", "Tech Talk"))


def test_event_validator_invalid_id():
    validator = EventValidator()
    try:
        validator.validate(Event(0, "2026-11-20", "18:30", "Tech Talk"))
        assert False
    except ValueError as err:
        assert "positive integer" in str(err)


def test_event_validator_invalid_date():
    validator = EventValidator()
    try:
        validator.validate(Event(1, "2026-02-30", "18:30", "Tech Talk"))
        assert False
    except ValueError as err:
        assert "YYYY-MM-DD" in str(err)


def test_event_validator_invalid_time():
    validator = EventValidator()
    try:
        validator.validate(Event(1, "2026-11-20", "25:00", "Tech Talk"))
        assert False
    except ValueError as err:
        assert "HH:MM" in str(err)


def test_event_validator_blank_description():
    validator = EventValidator()
    try:
        validator.validate(Event(1, "2026-11-20", "18:30", "   "))
        assert False
    except ValueError as err:
        assert "empty" in str(err)


# --- Registration Validator Tests ---

def test_registration_validator_valid():
    validator = RegistrationValidator()
    validator.validate(Registration("1234567890123", 1, "2026-11-27"))


def test_registration_validator_invalid_cnp():
    validator = RegistrationValidator()
    try:
        validator.validate(Registration("123", 1, "2026-11-27"))
        assert False
    except ValueError as err:
        assert "13 digits" in str(err)


def test_registration_validator_invalid_event_id():
    validator = RegistrationValidator()
    try:
        validator.validate(Registration("1234567890123", 0, "2026-11-27"))
        assert False
    except ValueError as err:
        assert "positive integer" in str(err)


def test_registration_validator_invalid_date():
    validator = RegistrationValidator()
    try:
        validator.validate(Registration("1234567890123", 1, "2026-99-99"))
        assert False
    except ValueError as err:
        assert "YYYY-MM-DD" in str(err)


def run_domain_tests():
    test_person_creation_and_getters()
    test_person_setters()
    test_person_equality()

    test_event_creation_and_getters()
    test_event_setters()
    test_event_equality()

    test_registration_creation_and_getters()
    test_registration_equality()

    test_person_validator_valid()
    test_person_validator_invalid_cnp_length()
    test_person_validator_invalid_cnp_characters()
    test_person_validator_blank_name()
    test_person_validator_multiple_errors()

    test_event_validator_valid()
    test_event_validator_invalid_id()
    test_event_validator_invalid_date()
    test_event_validator_invalid_time()
    test_event_validator_blank_description()

    test_registration_validator_valid()
    test_registration_validator_invalid_cnp()
    test_registration_validator_invalid_event_id()
    test_registration_validator_invalid_date()