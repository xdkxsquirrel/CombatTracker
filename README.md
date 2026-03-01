``` mermaid

classDiagram

    class Encounter {
        +int round_tracker
        +start_encounter()
        +end_encounter()
        +next_turn()
        +add_combatant()
        +remove_combatant()
    }

    class initiative {
        +roll_initiative()
        +rank_initiative_roll()
        +update_initiative_order()

    }

    class turn {
        +take_action()
        +take_bonus_action()
        +take_reaction()
        +pass()
    }

    class attack {
        +choose_target()
        +make_attack()
        +roll_damage()
        +Add_special_effect()
    }

    class 0_HP {
        +calculate_instant_death()
        +track_death_saving_throws()

    }

    class combatant {
        +string name
        +int initiative
        +int level
        +int armorClass
        +int maxHP
        +int currentHP
        +takeDamage()
        +heal()
        +applyCondition()
        +removeCondition()
        +isAlive() bool
    }

    Encounter --> initiative
    Encounter --> turn
    Encounter --> combatant
    turn o-- attack
    combatant o-- 0_HP

```
