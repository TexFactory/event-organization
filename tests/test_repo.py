import os
from domain.entities import Person, Event, Registration
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository
from repository.RegistrationRepo import RegistrationRepo


# --- Person Repository Tests ---

def test_person_repo_initial_state():
    repo = PersonRepository()
    assert len(repo) == 0
    assert repo.get_all() == []


def test_person_repo_add_and_get_all():
    repo = PersonRepository()
    p1 = Person("1234567890123", "Ana")
    p2 = Person("9876543210987", "Mihai")

    repo.add(p1)
    repo.add(p2)
    assert len(repo) == 2
    assert repo.get_all() == [p1, p2]


def test_person_repo_find_existing():
    repo = PersonRepository()
    p1 = Person("1234567890123", "Ana")
    repo.add(p1)
    assert repo.find("1234567890123") == p1


def test_person_repo_add_duplicate_cnp():
    repo = PersonRepository()
    repo.add(Person("1234567890123", "Ana"))
    try:
        repo.add(Person("1234567890123", "Duplicate"))
        assert False
    except ValueError as err:
        assert "already exists" in str(err)


def test_person_repo_find_missing():
    repo = PersonRepository()
    try:
        repo.find("0000000000000")
        assert False
    except ValueError as err:
        assert "not found" in str(err)


# --- Event Repository Tests ---

def test_event_repo_initial_state():
    repo = EventRepository()
    assert len(repo) == 0
    assert repo.get_all() == []


def test_event_repo_add_and_get_all():
    repo = EventRepository()
    e1 = Event(1, "2026-11-20", "18:00", "Meetup")
    e2 = Event(2, "2026-11-21", "19:00", "Workshop")

    repo.add(e1)
    repo.add(e2)
    assert len(repo) == 2
    assert repo.get_all() == [e1, e2]


def test_event_repo_find_existing():
    repo = EventRepository()
    e1 = Event(1, "2026-11-20", "18:00", "Meetup")
    repo.add(e1)
    assert repo.find(1) == e1


def test_event_repo_add_duplicate_id():
    repo = EventRepository()
    repo.add(Event(1, "2026-11-20", "18:00", "Meetup"))
    try:
        repo.add(Event(1, "2026-12-01", "10:00", "Duplicate"))
        assert False
    except ValueError as err:
        assert "already exists" in str(err)


def test_event_repo_find_missing():
    repo = EventRepository()
    try:
        repo.find(99)
        assert False
    except ValueError as err:
        assert "not found" in str(err)


# --- Registration Repository Tests ---

def test_registration_repo_initial_state():
    repo = RegistrationRepo()
    assert len(repo) == 0
    assert repo.get_all() == []


def test_registration_repo_add_and_find():
    repo = RegistrationRepo()
    r1 = Registration("1234567890123", 1, "2026-11-27")
    r2 = Registration("9876543210987", 2, "2026-11-27")

    repo.add(r1)
    repo.add(r2)
    assert len(repo) == 2
    assert repo.get_all() == [r1, r2]
    assert repo.find("1234567890123", 1) == r1


def test_registration_repo_add_duplicate():
    repo = RegistrationRepo()
    repo.add(Registration("1234567890123", 1, "2026-11-27"))
    try:
        repo.add(Registration("1234567890123", 1, "2026-11-28"))
        assert False
    except ValueError as err:
        assert "already registered" in str(err)


def test_registration_repo_find_missing():
    repo = RegistrationRepo()
    try:
        repo.find("1234567890123", 99)
        assert False
    except ValueError as err:
        assert "not found" in str(err)


def test_registration_repo_delete_and_bulk_deletes():
    repo = RegistrationRepo()
    r1 = Registration("1234567890123", 1, "2026-11-27")
    r2 = Registration("1234567890123", 2, "2026-11-27")
    r3 = Registration("9876543210987", 1, "2026-11-27")
    repo.add(r1)
    repo.add(r2)
    repo.add(r3)

    repo.delete(("9876543210987", 1))
    assert len(repo) == 2

    try:
        repo.delete(("9876543210987", 1))
        assert False
    except ValueError:
        assert True

    repo.delete_by_cnp("1234567890123")
    assert len(repo) == 0

    repo.add(r1)
    repo.add(r3)
    repo.delete_by_event_id(1)
    assert len(repo) == 0



def run_repository_tests():
    test_person_repo_initial_state()
    test_person_repo_add_and_get_all()
    test_person_repo_find_existing()
    test_person_repo_add_duplicate_cnp()
    test_person_repo_find_missing()

    test_event_repo_initial_state()
    test_event_repo_add_and_get_all()
    test_event_repo_find_existing()
    test_event_repo_add_duplicate_id()
    test_event_repo_find_missing()

    test_registration_repo_initial_state()
    test_registration_repo_add_and_find()
    test_registration_repo_add_duplicate()
    test_registration_repo_find_missing()
    test_registration_repo_delete_and_bulk_deletes()
