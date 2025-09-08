class fruit:
    def __init__(self, color, taste, shape, preference):
        self.color = color
        self.taste = taste
        self.shape = shape
        self.preference = preference
        #self.sample = sample

    #Getters
    def get_shape(self):
        return self.shape
    
    #Setters
    def set_shape(self, new_shape):
        self.shape = new_shape

    #Custom Methods
    def increase_preference(self):
        self.preference = self.preference + 1

    def show_fruit(self):
        print("Hello I am a fruit with {}, {}, {}, {}".format(self.color, self.shape, self.taste, self.preference))

apple = fruit("red", "sour", "round", 1)
apple.show_fruit()
apple.increase_preference()

print(apple.get_shape())
apple.set_shape("sphere")
apple.show_fruit()

banana = fruit("yellow", "sweet", "cylinder", 2)
banana.show_fruit()
banana.increase_preference()
banana.show_fruit()