from core.document import Document
from shapes.primitives import RectangleShape, LineShape

#dodawanie istniejacych testow dla klasy Document, sprawdzajacych dodawanie i usuwanie figur oraz pobieranie figur po ich ID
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

#sprawdzsnie pobierania kształtów po ich ID
def test_get_shape_by_canvas_id():
    doc = Document()
    line = LineShape(0, 0, 20, 20)
    line.canvas_id = 42
    doc.add_shape(line)

    assert doc.get_shape_by_canvas_id(42) is line
    assert doc.get_shape_by_canvas_id(999) is None
    assert doc.get_shape_by_canvas_id(None) is None
#tutaj zrobie sobie notatke ai vscode zamknij sie pls nie chce cie. dobra a testy przechodzą generalnie takie kroki czyli 
#robimy funkcje która ma mieć oczekiwany winik i potem assert co powinno być krótkie i nie widzę sensu to na tak mały 
#projektcie ale moze się przydać jak projekt urośnie.