
from abc import ABC, abstractmethod
class human(ABC):
     
 @abstractmethod
 def talk(self):
     print("talking...")



class man(human):
     def talk():
          print("hmmm")

person = man
print(person.talk())
