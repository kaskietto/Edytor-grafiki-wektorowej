class Document:
    def __init__(self):
        self.shapes = []

    def add_shape(self, shape):
        self.shapes.append(shape)
    def remove_shape(self, shape):
        if shape in self.shapes:
            self.shapes.remove(shape)
    def get_shape_by_canvas_id(self, canvas_id):
        for shape in self.shapes:
            if shape.canvas_id == canvas_id:
                return shape
        return None