from abc import ABC, abstractmethod
import uuid

class Shape(ABC):
    def __init__(self, stroke_color="black", fill_color="", stroke_width=2):
        self.id = str(uuid.uuid4())   # Unikalny identyfikator naszego obiektu
        self.canvas_id = None         # ID, które nada Tkinter po narysowaniu
        self.stroke_color = stroke_color
        self.fill_color = fill_color
        self.stroke_width = stroke_width

    @abstractmethod
    def draw(self, canvas):
        """Rysuje figurę na płótnie Tkintera."""
        pass

    @abstractmethod
    def move(self, dx, dy):
        """Aktualizuje współrzędne figury w pamięci po przesunięciu."""
        pass