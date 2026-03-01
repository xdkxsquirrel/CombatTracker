class Combatant(object):

    def __init__(self, name, max_health):
        self.name = name
        self.max_health = max_health
        self.current_health = max_health
        self.is_alive = True

    def take_damage(self, damage):
        self.current_health = self.current_health - damage
        if(self.current_health <= 0):
            self.current_health = 0
            self.just_died()

    def just_died(self):
        self.is_alive = False




