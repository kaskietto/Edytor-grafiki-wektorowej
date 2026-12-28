from abc import ABC, abstractmethod
import uuid

class Shape(ABC):
    #tylko tak dla zapmiatania z pomoca ai to znalazlem 
    def __init__(self, points=None, stroke_color="black", fill_color="", stroke_width=2, ):
        self.id = str(uuid.uuid4())   # Unikalny identyfikator naszego obiektu
        self.canvas_id = None         # ID, które nada Tkinter po narysowaniu
        self.stroke_color = stroke_color
        self.fill_color = fill_color
        self.stroke_width = stroke_width
        self.points = points
    #to jest narzedzie to zapisywania generalnie nie wiem dokonca jak to dziala ale chcial na kazde aby bylo osobne co jest cringe robie universalne
    
    def to_dict(self):
        return {
            "type": self.__class__.__name__,  # np. "RectangleShape", "LineShape"
            "points": self.points,
            "stroke_color": self.stroke_color,
            "stroke_width": self.stroke_width,
        }
    
    @abstractmethod
    def draw(self, canvas):
        """Rysuje figurę na płótnie Tkintera."""
        pass
    #Przsunięcie figury o dx i dy, aktualizując jej punkty
    def move(self, dx, dy):
        self.points = [(x + dx, y + dy) for x, y in self.points]
    #zapis do dict
    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "points": self.points,
            "stroke_color": self.stroke_color,
            "stroke_width": self.stroke_width,
        }