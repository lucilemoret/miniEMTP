from abc import ABC, abstractmethod

class Component(ABC):

    @abstractmethod
    def stamp(self, G, I, dt):
        pass

    def update(self, V, dt):
        pass