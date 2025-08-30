class Animals:
    def move(self):
        pass


class bird:
    def move(self):
        return "flying"
    
class man:
    def move(self):
        return "walking"
    
class whale:
    def move(self):
        return "swimming"
    
data = [man(), whale()]

for animals in data:
    print(animals.move())
    