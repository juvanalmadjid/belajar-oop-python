class Hero: #template/blueprint
	jumlah = 0  # Class Variabel / Static Variabel

	def __init__(self,inputName,inputHealth,inputPower,inputArmor):
		"""Instance Variabel""" # sebutannya
		self.name = inputName
		self.health = inputHealth
		self.power = inputPower
		self.armor = inputArmor
		Hero.jumlah += 1
		print("membuat Hero dengan nama " + inputName)


hero1 = Hero("sniper",100, 10, 4)
print(f"Jumlah Hero = {Hero.jumlah}")
hero2 = Hero("mirana",100, 15, 1)
print(f"Jumlah Hero = {Hero.jumlah}")
hero3 = Hero("ucup",1000, 100, 0)
print(f"Jumlah Hero = {Hero.jumlah}")