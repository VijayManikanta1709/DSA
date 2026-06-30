class Rectangle:
    def __init__(self,l,w):
        self._length=l
        self._width=w
    def area(self):
        return self._length*self._width
    def perimeter(self):
        return 2*(self._length+self._width)
class Cuboid(Rectangle):
    def __init__(self, l, w,h):
        super().__init__(l, w)
        self._height=h 
    def volume(self):
        return self.area()*self._height
    def display(self):
        print("Volume",self.volume())
        print("Area",self.area())
        print("Perimeter",self.perimeter())
c1=Cuboid(2,5,6)
c1.display()
