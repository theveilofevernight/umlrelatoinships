class Warrior:
    def special_move(self):
        print("Warrior swings a mighty sword!")

class Mage:
    def special_move(self):
        print("Mage casts a powerful spell!")

class Archer:
    def special_move(self):
        print("Archer shoots a precise arrow!")


def perform_move(character):
    character.special_move()


warrior = Warrior()
mage = Mage()
archer = Archer()


characters = [warrior, mage, archer]

for character in characters:
    perform_move(character)

#act 4
class HealthPotion:
    def use(self):
        print("You regain 50 HP!")

class ManaPotion:
    def use(self):
        print("You restore 30 MP!")

class SpeedBoost:
    def use(self):
        print("Your speed increases for 10 seconds!")


def apply_item(item):
    item.use()


healthpot = HealthPotion()
manapot = ManaPotion()
speedpot = SpeedBoost()

potions = [healthpot, manapot, speedpot]

for potion in potions:
    apply_item(potion)

#act 5 
#1. The use the same command to creat different outcomes.
#2. It shows us how pressing/doing the same action can have different results depending on the character or item being used.
#3. In fighting games such as mortal combat, the characters use different moves despite us prssing the same buttons