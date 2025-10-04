from dataclasses import dataclass, field
from sortedcontainers import SortedSet, SortedKeyList
import bisect
import unittest

@dataclass(order=True, unsafe_hash=True)
class Person:
    id: int
    age: int = field(compare = False)
    
prs1: Person = Person(123, 25)
prs2: Person = Person(100, 40) 
prs3: Person = Person(50, 40)
print(f"prs1 > prs2 is {prs1 > prs2}")
print (f"{prs3} == Person(50, None) is {prs3 == Person(50, None)}")
class Club: 
    def __init__(self):
        self.__sortedSet = SortedSet()
        self.__sortedKeyList = SortedKeyList(key=lambda p: (p.age, p.id))
    def addPerson(self, person: Person):
        if person in self.__sortedSet:
            raise ValueError(f"person with id {person.id} already exists")
        self.__sortedSet.add(person)
        self.__sortedKeyList.add(person)
    def getAllSortedId(self)-> list[Person]:
        return list(self.__sortedSet)
    def getAllSortedAgeId(self)->list[Person]:
        return list(self.__sortedKeyList)
    
    def getPersonsByAge(self, minAge: int, maxAge: int) -> list[Person]:
        if minAge > maxAge:
            return []
        
        left_index = self.__sortedKeyList.bisect_key_left((minAge, -float('inf')))
        right_index = self.__sortedKeyList.bisect_key_left((maxAge + 1, -float('inf')))
        
        return list(self.__sortedKeyList[left_index:right_index])


class Dictionary:
    def __init__(self):
        self.__word_set = set()
        self.__words = []
    
    def addWord(self, word: str) -> None:
        word_lower = word.lower()
        if word_lower not in self.__word_set:
            self.__word_set.add(word_lower)
            self.__words.append(word)
    
    def getWordsByPrefix(self, prefix: str) -> list[str]:
        prefix_lower = prefix.lower()
        result = []
        for word in self.__words:
            if word.lower().startswith(prefix_lower):
                result.append(word)
        return result
    
club: Club = Club()
club.addPerson(prs1)
club.addPerson(prs2)
club.addPerson(prs3)
print("sorted by id -> ", club.getAllSortedId())
print("sorted by age, id -> ", club.getAllSortedAgeId())


class TestClub(unittest.TestCase):
    def setUp(self):
        self.club = Club()
        self.person1 = Person(1, 25)
        self.person2 = Person(2, 30)
        self.person3 = Person(3, 25)
        self.person4 = Person(4, 35)
    
    def test_addPerson_success(self):
        self.club.addPerson(self.person1)
        self.club.addPerson(self.person2)
        sorted_by_id = self.club.getAllSortedId()
        self.assertIn(self.person1, sorted_by_id)
        self.assertIn(self.person2, sorted_by_id)
    
    def test_addPerson_duplicate_raises_value_error(self):
        self.club.addPerson(self.person1)
        with self.assertRaises(ValueError) as context:
            self.club.addPerson(self.person1)
        self.assertIn("person with id 1 already exists", str(context.exception))
    
    def test_getAllSortedId(self):
        self.club.addPerson(self.person3)
        self.club.addPerson(self.person1)
        self.club.addPerson(self.person2)
        result = self.club.getAllSortedId()
        expected = [self.person1, self.person2, self.person3]
        self.assertEqual(result, expected)
    
    def test_getAllSortedAgeId(self):
        self.club.addPerson(self.person3)
        self.club.addPerson(self.person1)
        self.club.addPerson(self.person2)
        self.club.addPerson(self.person4)
        result = self.club.getAllSortedAgeId()
        expected = [self.person1, self.person3, self.person2, self.person4]
        self.assertEqual(result, expected)
    
    def test_getPersonsByAge_exact_range(self):
        self.club.addPerson(self.person1)
        self.club.addPerson(self.person2)
        self.club.addPerson(self.person3)
        self.club.addPerson(self.person4)
        result = self.club.getPersonsByAge(25, 30)
        expected = [self.person1, self.person3, self.person2]
        self.assertEqual(result, expected)
    
    def test_getPersonsByAge_single_age(self):
        self.club.addPerson(self.person1)
        self.club.addPerson(self.person2)
        self.club.addPerson(self.person3)
        result = self.club.getPersonsByAge(25, 25)
        expected = [self.person1, self.person3]
        self.assertEqual(result, expected)
    
    def test_getPersonsByAge_no_matches(self):
        self.club.addPerson(self.person1)
        self.club.addPerson(self.person2)
        result = self.club.getPersonsByAge(40, 50)
        self.assertEqual(result, [])
    
    def test_getPersonsByAge_empty_club(self):
        result = self.club.getPersonsByAge(25, 30)
        self.assertEqual(result, [])
    
    def test_getPersonsByAge_invalid_range(self):
        self.club.addPerson(self.person1)
        result = self.club.getPersonsByAge(30, 25)
        self.assertEqual(result, [])


class TestDictionary(unittest.TestCase):
    def setUp(self):
        self.dictionary = Dictionary()
    
    def test_addWord_success(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("World")
        result = self.dictionary.getWordsByPrefix("")
        self.assertIn("Hello", result)
        self.assertIn("World", result)
    
    def test_addWord_case_insensitive_duplicates(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("HELLO")
        self.dictionary.addWord("hello")
        result = self.dictionary.getWordsByPrefix("")
        self.assertEqual(len([word for word in result if word.lower() == "hello"]), 1)
        self.assertEqual(result.count("Hello"), 1)
    
    def test_getWordsByPrefix_exact_match(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("World")
        self.dictionary.addWord("Help")
        result = self.dictionary.getWordsByPrefix("Hel")
        expected = ["Hello", "Help"]
        self.assertEqual(set(result), set(expected))
    
    def test_getWordsByPrefix_case_insensitive(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("Help")
        self.dictionary.addWord("World")
        result_lower = self.dictionary.getWordsByPrefix("hel")
        result_upper = self.dictionary.getWordsByPrefix("HEL")
        result_mixed = self.dictionary.getWordsByPrefix("Hel")
        expected = ["Hello", "Help"]
        self.assertEqual(set(result_lower), set(expected))
        self.assertEqual(set(result_upper), set(expected))
        self.assertEqual(set(result_mixed), set(expected))
    
    def test_getWordsByPrefix_preserves_case(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("HELLO")
        self.dictionary.addWord("Hello")
        result = self.dictionary.getWordsByPrefix("hel")
        self.assertEqual(result, ["Hello"])
    
    def test_getWordsByPrefix_no_matches(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("World")
        result = self.dictionary.getWordsByPrefix("xyz")
        self.assertEqual(result, [])
    
    def test_getWordsByPrefix_empty_prefix(self):
        self.dictionary.addWord("Hello")
        self.dictionary.addWord("World")
        self.dictionary.addWord("Help")
        result = self.dictionary.getWordsByPrefix("")
        expected = ["Hello", "World", "Help"]
        self.assertEqual(set(result), set(expected))
    
    def test_getWordsByPrefix_empty_dictionary(self):
        result = self.dictionary.getWordsByPrefix("hello")
        self.assertEqual(result, [])
    
    def test_addWord_empty_string(self):
        self.dictionary.addWord("")
        self.dictionary.addWord("")
        result = self.dictionary.getWordsByPrefix("")
        self.assertEqual(result, [""])


if __name__ == "__main__":
    print("=== Club Demo ===")
    club: Club = Club()
    club.addPerson(prs1)
    club.addPerson(prs2)
    club.addPerson(prs3)
    print("sorted by id -> ", club.getAllSortedId())
    print("sorted by age, id -> ", club.getAllSortedAgeId())
    print("persons aged 25-40:", club.getPersonsByAge(25, 40))
    
    print("\n=== Dictionary Demo ===")
    dict_demo = Dictionary()
    dict_demo.addWord("Hello")
    dict_demo.addWord("World")
    dict_demo.addWord("Help")
    dict_demo.addWord("HELLO")
    dict_demo.addWord("Python")
    dict_demo.addWord("Programming")
    
    print("All words:", dict_demo.getWordsByPrefix(""))
    print("Words starting with 'Hel':", dict_demo.getWordsByPrefix("Hel"))
    print("Words starting with 'hel':", dict_demo.getWordsByPrefix("hel"))
    print("Words starting with 'P':", dict_demo.getWordsByPrefix("P"))
    
    print("\n=== Running Unit Tests ===")
    unittest.main(argv=[''], exit=False, verbosity=2)


