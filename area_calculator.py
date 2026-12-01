# Area Calculator using Functions

# This function calculates the area of a rectangle.
def rectangle_area(length, width):
    return length * width

# This function calculates the area of a square.
def square_area(side):
    return side * side

# This function calculates the area of a circle.
def circle_area(radius):
    return 3.14 * radius * radius

print("Area Calculator")
print("1. Rectangle")
print("2. Square")
print("3. Circle")

choice = input("Choose a shape (1-3): ")

if choice == "1":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    print("Area of rectangle:", rectangle_area(length, width))
elif choice == "2":
    side = float(input("Enter side: "))
    print("Area of square:", square_area(side))
elif choice == "3":
    radius = float(input("Enter radius: "))
    print("Area of circle:", circle_area(radius))
else:
    print("Invalid choice. Please choose 1, 2, or 3.")
