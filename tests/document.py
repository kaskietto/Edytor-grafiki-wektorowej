from core.document import Document
from shapes.primitives import RectangleShape, LineShape


def test_document_add_and_remove_shape():
    doc = Document()
    rect = RectangleShape(0, 0, 50, 50)

    doc.add_shape(rect)
    assert len(doc.shapes) == 1
    assert doc.shapes[0] is rect

    doc.remove_shape(rect)
    assert len(doc.shapes) == 0


def test_remove_nonexistent_shape_does_not_crash():
    """Przypadek brzegowy: usuwanie figury, której nie ma w dokumencie."""
    doc = Document()
    rect = RectangleShape(0, 0, 10, 10)
    doc.remove_shape(rect)  # Nie powinno rzucić błędu
    assert len(doc.shapes) == 0


def test_get_shape_by_canvas_id():
    doc = Document()
    line = LineShape(0, 0, 20, 20)
    line.canvas_id = 42
    doc.add_shape(line)

    assert doc.get_shape_by_canvas_id(42) is line
    assert doc.get_shape_by_canvas_id(999) is None
    assert doc.get_shape_by_canvas_id(None) is None