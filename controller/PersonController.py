from domain.entities import Person


class PersonController:
    """Coordinates business operations and validation for Person entities."""

    def __init__(self, person_repo, person_validator,reg_repo):
        """
        Initializes PersonController with a repository and a validator.
        :param person_repo: PersonRepository instance
        :param person_validator: PersonValidator instance
        """
        self.__repo = person_repo
        self.__validator = person_validator
        self.__reg_repo = reg_repo

    def add_person(self, cnp, name):
        """
        Creates, validates, and stores a new Person.
        :param cnp: 13-digit CNP string
        :param name: person's full name
        :raises ValueError: if validation fails or CNP already exists
        """
        person = Person(cnp, name)
        self.__validator.validate(person)
        self.__repo.add(person)

    def get_all_persons(self):
        """
        Returns all stored persons.
        :return: list of Person instances
        """
        return self.__repo.get_all()
    def find_person(self,cnp):
        """
        returns a person by their cnp
        :param cnp: 13-digit CNP string
        :return: a person instance with the specific cnp
        """
        return self.__repo.find(cnp)

    def modify(self,cnp,name):
        """
        modfies and exisitng person name
        :param cnp: the cnp
        :param name: the name

        """
        updated_person=Person(cnp,name)
        self.__validator.validate(updated_person)
        self.__repo.modify(cnp,name)

    def delete(self,cnp):
        """
        deletes an existing person
        :param cnp: the cnp

        """
        self.__repo.delete(cnp)
        self.__reg_repo.delete_by_cnp(cnp)