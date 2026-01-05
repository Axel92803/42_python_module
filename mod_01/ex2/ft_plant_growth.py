class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self._age = age
        self.growth_rate = 1
        self.initial_height = height

    def grow(self):
        self.height += self.growth_rate

    def age(self):
        self._age += 1

    def get_info(self):
        return (f"{self.name}: {self.height}cm, {self._age} days old")


rose = Plant("Rose", 25, 30)

print("=== Day 1 ===")
print(rose.get_info())

for _ in range(6):
    rose.grow()
    rose.age

print("=== Day 7 ===")
print(rose.get_info())
print(f"Growth this week: {rose.height - rose.initial_height}cm")
