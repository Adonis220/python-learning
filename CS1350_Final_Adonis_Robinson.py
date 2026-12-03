purchases = [
    ("food", 12.5),
    ("books", 30.0),
    ("food", 7.5),
    ("games", 20.0),
    ("books", 15.0)
]

# Dictionary mapping each category to its total amount spent
def total_by_category(purchases):
    totals = {}

    for category, amount in purchases:
        totals[category] = totals.get(category, 0) + amount

    return totals


print(total_by_category(purchases))

#problem 2

cs = ["alice", "bob", "carol", "dave"]
math = ["carol", "eve", "alice", "frank"]

def compare_rosters(cs, math):
    cs_set = set(cs)
    math_set = set(math)

    both = cs_set.intersection(math_set)
    either = cs_set.union(math_set)
    exactly_one = cs_set.symmetric_difference(math_set)

    return both, either, exactly_one


both, either, exactly_one = compare_rosters(cs, math)

print("Both:", both)
print("Either:", either)
print("Exactly One:", exactly_one)

#problem 4
class Rectangle:

    # Constructor
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Calculate area
    def area(self):
        return self.width * self.height

    # Calculate perimeter
    def perimeter(self):
        return 2 * (self.width + self.height)

    # Compare two rectangles
    def __eq__(self, other):
        return (self.width == other.width and
                self.height == other.height)

    # String representation
    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

#example
r = Rectangle(3, 4)
print(r.area())  # Output: 12
print(r.perimeter())  # Output: 14
print(r)  # Output: Rectangle(width=3, height=4)
print(r == Rectangle(3, 4))  # Output: True
print(r == Rectangle(4, 3))  # Output: False
"""
retangle(0, 5) #value error check
rectangle(2, -1) #value error check
"""
