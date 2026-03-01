from src.Player import Player

class Encounter(object):

    def __init__(self):
        self.combatants = []
        self.round_tracker = 0

    def start_encounter(self):
        self.round_tracker = 1

    def add_player(self, name, max_health):
        player = Player(name, max_health)
        self.combatants.append(player)

    def get_combatant(self, name):
        return next((combatant for combatant in self.combatants if combatant.name == name), None)

    def __str__(self):
        list_of_names = ''
        for combatant in self.combatants:
            list_of_names += (combatant.name + ' ')
        return list_of_names





