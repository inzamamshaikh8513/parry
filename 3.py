class fruit:

  
    def __init__(self, name, color, species):
        self.name = name
        self.color = color
        self.species = species


bird = fruit('Parry', 'Blue', 'Macaw')

print("This is", bird.name, "I am a" ,bird.color, bird.species)