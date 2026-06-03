class Player:

    def __init__(self, name, alias=None, image_path=None):
        self.name = name
        self.alias = alias if alias else name
        self.image_path = image_path
        self.score = 0

    def add_score(self, points=1):
        self.score += points

    def reset_score(self):
        self.score = 0