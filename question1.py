class comic:
    def __init__(self, Year, Author):
        self.year = Year
        self.Author = Author
        return f"{self.year}{self.Author}"
    
class superhero(comic):
    def __init__(self, Year, Author, hero, villain):
        super().__init__(Year, Author) #this part shows imheritance as year and author are passed down from the class comic
        self.hero = hero
        self.villain = villain


comic1 = superhero(2024, "Paul Dini", "Zattanna", "Nimue Ravensong")
print(comic1.year)
print(comic1.Author)
print(comic1.hero)
print(comic1.villain)

