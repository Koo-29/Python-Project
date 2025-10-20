class Servant:
  def __init__(self,name,Class,mp = 5, durability = 5):
    self.name = name
    self.health = durability * 5
    self.max_health = durability * 5
    self.Class = Class
    self.mp = mp
    self.is_dead = False
  def __repr__(self):
    return "Servant name:{name} has {health} hit point remaining.There are a {Class} class servant.".format(name = self.name, health = self.health, Class = self.Class)

  def revive(self):
    self.is_dead = False

    if self.health <= 0:
      self.health = 1
    print("Servant {name} has revived".format(name = self.name))

  def is_defeated(self):
    self.is_dead = True
    if self.health != 0:
      self.health = 0
    print("Servant, {name} is defeated".format(name = self.name))

  def lose_health(self,amount):
    self.health -= amount

    if self.health <= 0:
      self.is_defeated()
    else:
      print("Servant,{name} has {health} health remaining.".format(name = self.name, health = self.health))

  def gain_health(self,amount):
    self.health += amount
    if self.is_dead :
     self.revive()
     self.health += amount

    if self.health >= self.max_health:
      self.health = self.max_health
    print("Servant,{name} has {health} health remaining.".format(name = self.name, health = self.health))

  def attack(self,other_servant):
    if self.is_dead:
      print("Servant,{name} has been defeated.".format(name = self.name))
    
    print("Servant,{my_servant} attacks servant{other_servant} for {damage} damage".format(my_servant = self.name, other_servant = other_servant.name, damage = self.mp))
    other_servant.lose_health(self.mp)
  def Noble_phantasm(self,other_servant):
   if self.Class == "Saber":
     print("Saber calls her Noble Phantasm true name, Excalliber,dealing 15 damage on {other_servant}".format(other_servant = other_servant.name))
     other_servant.lose_health(15)
   if self.Class == "Archer":
     if self.health <= 3 and self.health > 0:
      print("Acher sacrifices himself to use his Noble Phantasm, Stellar")
      other_servant.lose_health(self.mp * 3)
     else:
       self.mp *= 1.5  
       print("Acher gains buffs  ") 
   if self.Class == "Lancer":
     if other_servant.health < self.health:
       print("Lancer uses his Noble Phantasm, Gal Bogr causing 20 damage")
       other_servant.lose_health(20)
     else:
       print("Lancer throw his Noble Phantasm on {} ".format(other_servant.name))
       other_servant.mp -= 2

class Master():
  def __init__ (self,servant,name,num_orders = 3):
    self.servant = servant
    self.num_orders = num_orders
    self.name = name
  def __repr__(self):
    return "Master, {name} has summoned {servant} as hisher servant".format(name = self.name, servant = self.servant.name)

  def use_order(self,other_master):
    if self.num_orders > 0:
      print("You use 1 order to use phantasm noble")
      self.servant.Noble_phantasm(other_master.servant)
      self.num_orders -= 1
    else:
      print("You have used all your orders")

  def attack_other_Master(self, other_master):
    self.servant.attack(other_master.servant)


a = Servant("Atria Pendragon","Saber")
b = Servant("Arash", "Archer",6,4)
c = Servant("Cu Cullain","Lancer",4)


master1_name = input("Welcome to Holy Grail War, You are chosen by Big Holy Grail to be a master.Please enter your name: ")    

master2_name = input("Hi master {} , Lets find your oponent.Enter your opponent name: ".format(master1_name) )

choice1 = input("Welcome" + str(master1_name) + " and " + str(master2_name) + ".Now please select your servant, Master1 :: ")
if choice1 == "a":
  servant1 = a
elif choice1 == "b":
  servant1 = b
elif choice1 == "c":
  servant1 = c
else:
  servant1 = a
choice2 = input("Now its your turn Master 2,Please select your servant :: ")
while(choice2 == choice1):
  choice2 = input("Seem your choice is same as master1 please choose again")
if choice2 == "a":
  servant2 = a
elif choice2 == "b":
  servant2 = b
elif choice2 == "c":
  servant2 = c
else:
  servant1 = b



master1 = Master(servant1,master1_name)
master2 = Master(servant2,master2_name)

print("Now ready to fight.Here are our Masters details")
print(master1)
print(master2)
master1.attack_other_Master(master2)
master2.attack_other_Master(master1)
master1.use_order(master2)