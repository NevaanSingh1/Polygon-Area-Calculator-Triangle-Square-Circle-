print("Please choose an option:")
print("1. Area of Triangle")
print("2. Area of Square")
print("3. Area of Circle")

user_choice = input("Enter your choice (1,2,3): ")

class Triangle:
    def __init__(self):
        self.height = float(input("Enter the height of the triangle in cm: "))
        self.base = float(input("Enter the base of the triangle in cm: "))
    def area(self):
        print("My area is", self.base * self.height / 2)

class Square:
    def __init__(self, side):
        self.side = side
    def area(self):
        print("My area is", self.side * self.side)

class circle: 
    def __init__ (self, radius):
         self.radius = radius

    def area (self):
         print("My area is ", 3.14 * self.radius *self.radius)

if user_choice == "1":
    print("You chose Option A, the area of a Triangle.")
    tri = Triangle()
    tri.area()
elif user_choice == "2":
    print("You chose Option B, the area of a square.")
    side = float(input("Enter the side of the square in cm: "))
    sq = Square(side)
    sq.area()
elif user_choice == "3":
    print("You chose Option C, the area of a circle.")
    radius = float(input("Enter the radius of the circle in cm: "))
    cir = circle(radius)
    cir.area()

else:
    print("Invalid choice. Please enter 1 or 2.")
