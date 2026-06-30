class Circle:
    def __init__(self,r):
        self._radius=r
    def area(self):
        return 3.14*(self._radius**2)
class Sphere(Circle):
    def __init__(self, r):
        super().__init__(r)
    def volume(self):
        return (4/3)*3.14*(self._radius**3)

    def display(self):
        print("Area of Circle",self.area())
        print("Radius : ",self._radius)
        print("Volume : ",self.volume())
    #Radius
    #Area of circle
    #Volume of sphere
        
class Cylinder(Circle):
    def __init__(self, r,h):
        super().__init__(r)
        self.__height=h
    def volume_cyclinder(self):
        return 3.14*(self._radius**2)*self.__height
    def display(self):
        print("Area of Circle",self.area())
        print("Radius : ",self._radius)
        print("Volume : ",self.volume_cyclinder())
        #Raius
        #Area
        #Volume
c1=Sphere(5)
c2=Cylinder(5,10)
c1.display()
c2.display()