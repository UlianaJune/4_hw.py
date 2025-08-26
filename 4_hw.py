ДЗ 4/1

class Rectangle:
def __init__(self, a, b):
self.a = a
self.b = b
def perimeter(self):
    return 2 *(self.a + self.b)
def square(self):
    return self.a * self.b

pop1 = Rectangle(1, 2)
pop2 = Rectangle(3, 4)
pop3 = Rectangle(5, 6)

print(f": square={pop1.square()}, perimeter={pop1.perimeter()}")
print(f": square={pop2.square()}, perimeter={pop2.perimeter()}")
print(f": square={pop3.square()}, perimeter={pop3.perimeter()}")

ДЗ 4/2
class Math:
def __init__(self a, b):
self.a = a
self.b = b
def addition(self):
    print(self.a + self.b)
def multiplication(self):
    print(self.a * self.b)
def division(self):
    print(self.a / self.b)
def subtraction(self):
    print(self.a - self.b)

pop1 = Math(3, 5)

pop1.addition()

ДЗ 4/3

class SberButton:
def __init__(self, text, tupe, loc):
self.text = text
self.tupe = "button"
self.loc = " "

def click(self):
    return f"Click on button {self.text}"

buttons = [
SberButton("Text Box")
SberButton("Check Box")
SberButton("Radio Button")
SberButton("Web Tables")
SberButton("Buttons")
SberButton("Links")
SberButton("Broken Links - Images")
SberButton("Upload and Download")
SberButton("Dynamic Properties")
]

   print("Text all buttons:")
for oop in buttons:
   print(f"{oop.text} ({oop.tupe})")

   print("\n Click by buttons")

for oop in buttons
    print(oop.click())
