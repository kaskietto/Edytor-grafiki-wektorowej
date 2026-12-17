class Document:
    def __init__(self):
        self.shapes = []

    def add_shape(self, shape):
        self.shapes.append(shape)
    def remove_shape(self, shape):
        if shape in self.shapes:
            self.shapes.remove(shape)