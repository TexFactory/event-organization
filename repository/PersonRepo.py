

class PersonRepository:
    """In-memory repository for storing and managing Person entities."""

    def __init__(self):
        """Initializes an empty dictionary of persons keyed by CNP."""
        self.__persons = {}

    def add(self, person):
        """
        Adds a new person to the repository.
        :param person: Person instance to store
        :raises ValueError: if a person with the same CNP already exists
        """
        cnp = person.get_cnp()
        if cnp in self.__persons:
            raise ValueError(f"Person with CNP {cnp} already exists.")
        self.__persons[cnp] = person

    def find(self, cnp):
        """
        Finds and returns a person by CNP.
        :param cnp: 13-digit CNP string
        :return: matching Person instance
        :raises ValueError: if no person with the given CNP exists
        """
        if cnp not in self.__persons:
            raise ValueError(f"Person with CNP {cnp} was not found.")
        return self.__persons[cnp]

    def get_all(self):
        """
        Returns a list of all stored persons.
        :return: list of Person instances
        """
        return list(self.__persons.values())

    def __len__(self):
        """Returns the total number of stored persons."""
        return len(self.__persons)

    def delete(self, cnp):
        if not cnp in self.__persons:
            raise ValueError("Person not found.")
        del self.__persons[cnp]

    def modify(self,cnp,name):
        if not cnp in self.__persons:
            raise ValueError("Person not found.")
        self.__persons[cnp].set_name(name)

    def __iter__(self):
        return iter(self.__persons.values())