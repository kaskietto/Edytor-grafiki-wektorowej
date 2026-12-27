from shapes.primitives import RectangleShape, LineShape, EllipseShape
#tutaj wszystko jest zrobione przez ai wiec po prostu 
SHAPE_CLASSES = {
    "RectangleShape": RectangleShape,
    "LineShape": LineShape,
    "EllipseShape": EllipseShape,
}


def shape_from_dict(data: dict):
    shape_type = data.get("type")
    shape_cls = SHAPE_CLASSES.get(shape_type)

    if shape_cls is None:
        raise ValueError(f"Nieznany typ figury: {shape_type}")

    # JSON zamienia krotki (x, y) na listy [x, y], więc przywracamy krotki
    points = [tuple(p) for p in data["points"]]

    return shape_cls(
        points=points,
        stroke_color=data.get("stroke_color", "black"),
        stroke_width=data.get("stroke_width", 2),
    )