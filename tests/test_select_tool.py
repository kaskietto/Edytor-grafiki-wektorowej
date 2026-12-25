from core.document import Document
from shapes.primitives import RectangleShape, LineShape
from tools.select_tool import SelectionTool


class DummyEvent:
    """Prosta atrapa zdarzenia myszy z Tkintera."""
    def __init__(self, x, y):
        self.x = x
        self.y = y


class DummyCanvas:
    """Atrapa płótna obsługująca metody używane przez SelectionTool."""
    def __init__(self):
        self.current_item = None
        self.item_types = {}
        self.configs = {}
        self.moves = []

    def find_withtag(self, tag):
        if tag == "current" and self.current_item is not None:
            return (self.current_item,)
        return ()

    def type(self, canvas_id):
        return self.item_types.get(canvas_id, "rectangle")

    def itemconfig(self, canvas_id, **kwargs):
        self.configs[canvas_id] = kwargs

    def move(self, canvas_id, dx, dy):
        self.moves.append((canvas_id, dx, dy))


def test_select_rectangle_highlights_outline():
    doc = Document()
    canvas = DummyCanvas()
    rect = RectangleShape(10, 10, 50, 50, stroke_color="black")
    rect.canvas_id = 1
    doc.add_shape(rect)

    canvas.current_item = 1
    canvas.item_types[1] = "rectangle"

    tool = SelectionTool(canvas, doc)
    tool.on_press(DummyEvent(20, 20))

    assert tool.selected_shape is rect
    assert tool.is_dragging is True
    assert canvas.configs[1] == {"outline": "red"}


def test_select_line_highlights_fill():
    doc = Document()
    canvas = DummyCanvas()
    line = LineShape(0, 0, 100, 100, stroke_color="blue")
    line.canvas_id = 2
    doc.add_shape(line)

    canvas.current_item = 2
    canvas.item_types[2] = "line"

    tool = SelectionTool(canvas, doc)
    tool.on_press(DummyEvent(50, 50))

    assert tool.selected_shape is line
    assert canvas.configs[2] == {"fill": "red"}


def test_drag_moves_shape_and_canvas():
    doc = Document()
    canvas = DummyCanvas()
    rect = RectangleShape(10, 20, 60, 70)
    rect.canvas_id = 1
    doc.add_shape(rect)

    canvas.current_item = 1
    tool = SelectionTool(canvas, doc)

    # Kliknięcie w (20, 20) i przeciągnięcie do (35, 10) -> przesunięcie o (+15, -10)
    tool.on_press(DummyEvent(20, 20))
    tool.on_drag(DummyEvent(35, 10))

    assert (rect.x1, rect.y1, rect.x2, rect.y2) == (25, 10, 75, 60)
    assert canvas.moves == [(1, 15, -10)]


def test_release_stops_dragging_but_keeps_selection():
    doc = Document()
    canvas = DummyCanvas()
    rect = RectangleShape(0, 0, 50, 50)
    rect.canvas_id = 1
    doc.add_shape(rect)

    canvas.current_item = 1
    tool = SelectionTool(canvas, doc)

    tool.on_press(DummyEvent(10, 10))
    tool.on_release(DummyEvent(10, 10))
    tool.on_drag(DummyEvent(100, 100))  # Po puszczeniu myszy nie powinno już przesuwać

    assert tool.is_dragging is False
    assert tool.selected_shape is rect
    assert (rect.x1, rect.y1, rect.x2, rect.y2) == (0, 0, 50, 50)


def test_click_empty_space_deselects_and_restores_color():
    doc = Document()
    canvas = DummyCanvas()
    rect = RectangleShape(0, 0, 50, 50, stroke_color="black")
    rect.canvas_id = 1
    doc.add_shape(rect)

    canvas.current_item = 1
    tool = SelectionTool(canvas, doc)

    # Zaznaczenie figury
    tool.on_press(DummyEvent(10, 10))
    assert canvas.configs[1] == {"outline": "red"}

    # Kliknięcie w puste tło
    canvas.current_item = None
    tool.on_press(DummyEvent(200, 200))

    assert tool.selected_shape is None
    assert canvas.configs[1] == {"outline": "black"}


def test_drag_without_selection_does_not_crash():
    """Przypadek brzegowy: przeciąganie myszą, gdy nic nie jest zaznaczone."""
    doc = Document()
    canvas = DummyCanvas()
    tool = SelectionTool(canvas, doc)

    tool.on_drag(DummyEvent(50, 50))
    assert canvas.moves == []