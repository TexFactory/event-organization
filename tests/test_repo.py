from domain.entities import Person, Event
from repository.PersonRepo import PersonRepository
from repository.EventRepo import EventRepository


def test_person_repository():
    repo = PersonRepository()
    assert len(repo) == 0
    assert repo.get_all() == []

    p1 = Person("1234567890123", "Ana")
    p2 = Person("9876543210987", "Mihai")

    repo.add(p1)
    repo.add(p2)
    assert len(repo) == 2
    assert repo.find("1234567890123") == p1
    assert repo.get_all() == [p1, p2]

    # Duplicate CNP raises ValueError
    try:
        repo.add(Person("1234567890123", "Duplicate"))
        assert False
    except ValueError as err:
        assert "already exists" in str(err)

    # Missing CNP in find raises ValueError
    try:
        repo.find("0000000000000")
        assert False
    except ValueError as err:
        assert "not found" in str(err)


def test_event_repository():
    repo = EventRepository()
    assert len(repo) == 0
    assert repo.get_all() == []

    e1 = Event(1, "2026-11-20", "18:00", "Meetup")
    e2 = Event(2, "2026-11-21", "19:00", "Workshop")

    repo.add(e1)
    repo.add(e2)
    assert len(repo) == 2
    assert repo.find(1) == e1
    assert repo.get_all() == [e1, e2]

    # Duplicate ID raises ValueError
    try:
        repo.add(Event(1, "2026-12-01", "10:00", "Duplicate"))
        assert False
    except ValueError as err:
        assert "already exists" in str(err)

    # Missing ID in find raises ValueError
    try:
        repo.find(99)
        assert False
    except ValueError as err:
        assert "not found" in str(err)


def run_repository_tests():
    test_person_repository()
    test_event_repository()