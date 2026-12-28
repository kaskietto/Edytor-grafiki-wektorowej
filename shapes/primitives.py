from shapes.base_shape import Shape
#dodawanie podstaowowych kształtów takich jak prostokąt i linia reszta moze potem nie jest to trudne jest to opisane 
# w dokumentacji tkintera jak oval itp
# ai pomogło generalnie co mam w tym zrobic i pokazało pierwsza klase


#kilka updatow teraz generalnie sie zmienilo bo uswiadomilem sobie ze ai jest troche glupie jak robi sie po kolei i nie daje 
# sie wszystkiego zrobic na raz wiec teraz usuwam w jaki sposob sa wybierane punkty bo kazdy ma miec punkty wiec to krotka
#i teraz jest uniwersalne metody ktore jak dziala generalnie teraz dziala to najprosciej bierzemy z punktow x1 i y1 i x2 i y2 i to jest to co potrzebujemy do rysowania prostokata i linii i elipsy wiec teraz jest to uniwersalne
# i robimy to samo co poprzedni i w zasadzie tyle nie robie jakieś uniwersalnej formuly poniewaz moze bedzie troche inne \
# forma ich rysowania to nadal kazde ma indiwidualne draw ale move zmienilem na razie na po prostu zmienienie points i ich 
# po prostu narysowanie

class RectangleShape(Shape):
    def draw(self, canvas):
        (x1, y1), (x2, y2) = self.points
        self.canvas_id = canvas.create_rectangle(
            x1, y1, x2, y2,
            outline=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id


class LineShape(Shape):
    def draw(self, canvas):
        [(x1, y1), (x2, y2)] = self.points
        self.canvas_id = canvas.create_line(
            x1, y1, x2, y2,
            fill=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id


class EllipseShape(Shape):
    def draw(self, canvas):
        [(x1, y1), (x2, y2)] = self.points
        self.canvas_id = canvas.create_oval(
            x1, y1, x2, y2,
            outline=self.stroke_color,
            width=self.stroke_width
        )
        return self.canvas_id

    