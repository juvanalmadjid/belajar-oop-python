class Hero:
	jumlah_hero = 0  # Class Variabel

	def __init__(self, inputName, inputHealth, inputPower, inputArmor):
		"""Instance Variabel"""
		self.name = inputName
		self.health = inputHealth
		self.power = inputPower
		self.armor = inputArmor
		Hero.jumlah_hero += 1

	# Void Function, method tanpa return, tanpa argumen
	def siapa(self):
		print("namaku adalah " + self.name)

	# Method dengan Argumen, tanpa return
	def healthUp(self,up):
		self.health += up

	# Method dengan return, tanpa argumen
	def getHealth(self):
		return self.health
	
	# Method dengan return dan argumen
	def logikagweh(self, boostPower):
		self.power += boostPower
		return self.power


hero1 = Hero('sniper', 100, 10, 5)
hero2 = Hero('mario bros', 90, 5, 10)

hero1.siapa()
hero1.healthUp(10)


print(hero1.getHealth()) # ini sama aja dengan print(hero1.health)
print(hero1.logikagweh(50))