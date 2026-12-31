class GameCharacter:
    def __init__(self, name):
        self._name    = name
        self._health  = 100
        self._mana    = 50
        self._level   = 1

    @property
    def name(self):
        return self._name

    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, new_health):
        if new_health >= 100:
            self._health = 100
        elif new_health <= 0:
            self._health = 0
        else:
            self._health = new_health

    @property
    def mana (self):
        return self._mana

    @mana.setter
    def mana(self, new_mana):
        if new_mana >= 50:
            self._mana = 50
        elif new_mana <= 0:
            self._mana = 0
        else:
            self._mana = new_mana


    @property
    def level (self):
        return self._level

    def level_up (self):
        self._level  += 1
        print(f"{self._name} leveled up to {self._level}!")
        self.health  = 100
        self.mana    = 50

    def __str__(self):
        formated_text = ''
        formated_text = formated_text + f"Name: {self.name}\n"
        formated_text = formated_text + f"Level: {self.level}\n"
        formated_text = formated_text + f"Health: {self.health}\n"
        formated_text = formated_text + f"Mana: {self.mana}"
        
        return formated_text

def main():
    hero = GameCharacter('Kratos') # Creates a new character named Kratos
    print(hero)  # Displays the character's stats

    hero.health -= 30  # Decreases health by 30
    hero.mana -= 10    # Decreases mana by 10
    print(hero)  # Displays the updated stats

    hero.level_up()  # Levels up the character
    print(hero)  # Displays the stats after leveling up

if __name__ == "__main__":
    main()