from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

#dobra to było zrobionie przez ai ale muszę to wytłumaczyć jak to dziala bo jest dobre przynajmniej tak mi się wydaje
#to jest pierwsza komenda ktora dodaje do stacku jakas akcje oraz undu czyli to jest po prostu definiowane jako 
# jakis obiekt ktory jest w stanie sie usuwac sam siebie  oraz siebie tworzyc jest to polaczone z command ktore przez
# polaczenie z command manager jest w stanie brac dane akcje nie wazne jakie sa i je wykorzystywac aby je cofac itp
class AddShapeCommand(Command):
    def __init__(self, document, canvas, shape):
        self.document = document
        self.canvas = canvas
        self.shape = shape

    def execute(self):
        self.document.add_shape(self.shape)
        self.shape.draw(self.canvas)

    def undo(self):
        self.document.remove_shape(self.shape)
        if self.shape.canvas_id is not None:
            self.canvas.delete(self.shape.canvas_id)
            self.shape.canvas_id = None
#to ja zrobilem w calosci nawet ai pochwalilo essa

class DeleteShapeCommand(Command):
    def __init__(self, document, canvas, shape):
        self.document = document
        self.canvas = canvas
        self.shape = shape

    def execute(self):
        self.document.remove_shape(self.shape)
        if self.shape.canvas_id is not None:
            self.canvas.delete(self.shape.canvas_id)
            self.shape.canvas_id = None
       

    def undo(self):
        self.document.add_shape(self.shape)
        self.shape.draw(self.canvas)
#napisalem petlami zapomnialem ze mam funkcje to przesuwania ale to jest po prostu kolejna funkcja do stacku nie komentuje tego 
#zbyt bardzo ze sie zrobilem znowu petle
class MoveShapeCommand(Command):
    def __init__(self, canvas, shape, dx, dy):
        self.canvas = canvas
        self.shape = shape
        self.dx = dx
        self.dy = dy

    def execute(self):
        self.shape.move(self.dx, self.dy)
        if self.shape.canvas_id is not None:
            self.canvas.move(self.shape.canvas_id, self.dx, self.dy)

    def undo(self):
        self.shape.move(-self.dx, -self.dy)
        if self.shape.canvas_id is not None:
            self.canvas.move(self.shape.canvas_id, -self.dx, -self.dy)



class CommandManager:
    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []

    def execute(self, command):
        command.execute()
        self.undo_stack.append(command)
        self.redo_stack.clear()  # Nowa akcja kasuje starą "przyszłość" (redo)

    def undo(self):
        if not self.undo_stack:
            return
        command = self.undo_stack.pop()
        command.undo()
        self.redo_stack.append(command)

    def redo(self):
        if not self.redo_stack:
            return
        command = self.redo_stack.pop()
        command.execute()
        self.undo_stack.append(command)