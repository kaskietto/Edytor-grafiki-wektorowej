import pytest
from shapes.primitives import RectangleShape, LineShape


class DummyCanvas:
    """Prosta atrapa płótna (Mock) do testowania metody draw() bez GUI."""
    def __init__(self):
        self.created_items = []

    def create_rectangle(self, x1, y1, x2, y2, **kwargs):
        self.created_items.append(("rect", x1, y1, x2, y2, kwargs))
        return len(self.created_items)

    def create_line(self, x1, y1, x2, y2, **kwargs):
        self.created_items.append(("line", x1, y1, x2, y2, kwargs))
        return len(self.created_items)


def test_rectangle_initialization_and_move():
    rect = RectangleShape(10, 20, 100, 200, stroke_color="red", stroke_width=3)
    assert (rect.x1, rect.y1, rect.x2, rect.y2) == (10, 20, 100, 200)
    assert rect.stroke_color == "red"
    assert rect.stroke_width == 3

    rect.move(15, -5)
    assert (rect.x1, rect.y1, rect.x2, rect.y2) == (25, 15, 115, 195)


def test_rectangle_move_zero():
    rect = RectangleShape(0, 0, 50, 50)
    rect.move(0, 0)
    assert (rect.x1, rect.y1, rect.x2, rect.y2) == (0, 0, 50, 50)


def test_line_draw_assigns_canvas_id():
    canvas = DummyCanvas()
    line = LineShape(0, 0, 100, 100)
    canvas_id = line.draw(canvas)

    assert canvas_id == 1
    assert line.canvas_id == 1
    assert len(canvas.created_items) == 1
    assert canvas.created_items[0][0] == "line"


def test_shapes_have_unique_ids():
    r1 = RectangleShape(0, 0, 10, 10)
    r2 = RectangleShape(0, 0, 10, 10)
    assert r1.id != r2.id