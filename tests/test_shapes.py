import pytest
from shapes.primitives import RectangleShape, LineShape, EllipseShape

#tutaj jest miejsce na testy napisane na ai przepraszam ze naprawde nie obchodzi mnie pisanie testow, wiec ai to zrobi ale opisze jakie rzeczy sprawdza
#co jest w sumie lepsze bo sam bym pewno nie wpadł na przypadki graniczne

#j per dobra trzeba tu wszystko pozamieniac
#vscode ai nie jest zle jak zrobilem pierwsza poprawke to od razu sie domyslilo
class DummyCanvas:
    def __init__(self):
        self.created_items = []

    def create_rectangle(self, x1, y1, x2, y2, **kwargs):
        self.created_items.append(("rect", x1, y1, x2, y2, kwargs))
        return len(self.created_items)

    def create_line(self, x1, y1, x2, y2, **kwargs):
        self.created_items.append(("line", x1, y1, x2, y2, kwargs))
        return len(self.created_items)
    def create_oval(self, x1, y1, x2, y2, **kwargs):
        self.created_items.append(("oval", x1, y1, x2, y2, kwargs))
        return len(self.created_items)

# teraz kilka metod testowych sprawdzających różne przypadki użycia klasy RectangleShape i LineShape
def test_rectangle_initialization_and_move():
    rect = RectangleShape([(10, 20), (100, 200)], stroke_color="red", stroke_width=3)
    assert (rect.x1, rect.y1, rect.x2, rect.y2) == (10, 20, 100, 200)
    assert rect.stroke_color == "red"
    assert rect.stroke_width == 3

    rect.move(15, -5)
    assert (rect.points) == ([(25, 15), (115, 195)])

#poprzedni był normalny teraz jak jest zero 
def test_rectangle_move_zero():
    rect = RectangleShape([(0, 0), (50, 50)])
    rect.move(0, 0)
    assert (rect.points) == ([(0, 0), (50, 50)])

#tutaj sprawdzamy czy metoda draw() działa poprawnie i czy przypisuje canvas_id
def test_line_draw_assigns_canvas_id():
    canvas = DummyCanvas()
    line = LineShape([(0, 0), (100, 100)])
    canvas_id = line.draw(canvas)

    assert canvas_id == 1
    assert line.canvas_id == 1
    assert len(canvas.created_items) == 1
    assert canvas.created_items[0][0] == "line"

#tutaj po prostu czy dwa obiekty mają różne id, bo powinny
def test_shapes_have_unique_ids():
    r1 = RectangleShape([(0, 0), (10, 10)])
    r2 = RectangleShape([(0, 0), (10, 10)])
    assert r1.id != r2.id

def test_oval_move_zero():
    oval = EllipseShape([(0, 0), (50, 50)])
    oval.move(0, 0)
    assert (oval.points) == ([(0, 0), (50, 50)])