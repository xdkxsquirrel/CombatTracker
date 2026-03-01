from src.Combatant import Combatant

class Player(Combatant):

    def __init__(self, name, max_health):
        super().__init__(name, max_health)
        self.experience = 0

    def gain_experience(self, experience_gained):
        self.experience += experience_gained
