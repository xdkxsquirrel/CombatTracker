from src.Encounter import Encounter

def main():
    en = Encounter()
    en.add_player("Bobert", 100)
    en.add_player("Karensue", 50001)
    KS = en.get_combatant("Karensue")

    damage_to_take = 5
    KS.take_damage(damage_to_take)
    if(KS.is_alive):
        print("Shit she didn't die")
    else:
        print("Bitch Dead")

    damage_to_take = KS.current_health
    KS.take_damage(damage_to_take)
    if(KS.is_alive):
        print("Shit she didn't die")
    else:
        print("Bitch Dead")

main()
