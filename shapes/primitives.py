from shapes.base_shape import Shape
#dodawanie podstaowowych kształtów takich jak prostokąt i linia reszta moze potem nie jest to trudne jest to opisane 
# w dokumentacji tkintera jak oval itp
# ai pomogło generalnie co mam w tym zrobic i pokazało pierwsza klase
class RectangleShape(Shape):
    def __init__(self, x1, y1, x2, y2, **kwargs):
        super().__init__(**kwargs)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
    #kwargs pozwala na przekazanie dodatkowych argumentów do konstruktora klasy bazowej Shape, takich jak stroke_color, fill_c
    #jak czegoś brakuje trzeba zobayczc na podstawowe kszatly w base shape    
    def draw(self, canvas):
        self.canvas_id = canvas.create_rectangle(
            self.x1, self.y1, self.x2, self.y2,
            outline=self.stroke_color,
            fill=self.fill_color,
            width=self.stroke_width
        )
        return self.canvas_id

    def move(self, dx, dy):
        self.x1 += dx
        self.y1 += dy
        self.x2 += dx
        self.y2 += dy


class LineShape(Shape):
    def __init__(self, x1, y1, x2, y2, **kwargs):
        super().__init__(**kwargs)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def draw(self, canvas):
        self.canvas_id = canvas.create_line(
            self.x1, self.y1, self.x2, self.y2,
            fill=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id

    def move(self, dx, dy):
        self.x1 += dx
        self.y1 += dy
        self.x2 += dx
        self.y2 += dy