from abc import ABC, abstractmethod
#generalnie to tak ai poleciło mi aby dzisiaj stworzyć kilka funkcji i generalnie stworzyłem szkielet
#ale poleciło mi także aby zrobić abc class ktore blokuje w praktyce nie zastąpanie wszystkich funkcji zobaczy się czy jest to
# potrzebne
class BaseTool(ABC):
    def __init__(self, canvas, document):
        self.canvas = canvas
        self.document = document

    @abstractmethod
    def on_press(self, event):
        pass

    @abstractmethod
    def on_drag(self, event):
        pass

    @abstractmethod
    def on_release(self, event):
        pass