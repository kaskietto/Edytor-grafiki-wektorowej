import json
from shapes.factory import shape_from_dict

#to jest po prostu wczytywanie i zapisywanie to takze zrobilo ai
def save_document(document, filepath):
    data = {
        "shapes": [shape.to_dict() for shape in document.shapes]
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_document(document, canvas, filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 1. Czyścimy obecny dokument i płótno
    document.shapes.clear()
    canvas.delete("all")

    # 2. Odtwarzamy każdą figurę przez fabrykę i rysujemy na płótnie
    for shape_data in data.get("shapes", []):
        shape = shape_from_dict(shape_data)
        document.add_shape(shape)
        shape.draw(canvas)