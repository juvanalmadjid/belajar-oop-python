			# Override Method
# Meng-Override(menimpa) Method yang ada di superClass

class Hero:
	def __init__(self,name,health):
		self.name = name
		self.health = health

	def showInfo(self):
		print("showInfo di class Hero")
		print("{} health: {}".format(
			self.name,
			self.health
			)
		)


class Hero_intelligent(Hero):
	def __init__(self,name): # ini juga sebenanrya ketimpa, tapi karna pakai super().__init__() jadinya ga ketimpa
		super().__init__(name,100)

	# override
	def showInfo(self): # method yang namanya sama di superClass akan ditimpa
		print("showInfo di subclass Hero_intelligent")
		print("{} \n\tTipe: intelligent, \n\thealth: {}".format(
			self.name,
			self.health
			)
		)


class Hero_strength(Hero):
	def __init__(self,name): 
		super().__init__(name,200)


lina = Hero_intelligent('lina')
axe = Hero_strength('axe') 

lina.showInfo() # akan menampilkan showInfo yang di subClass, karna sudah ditimpa
axe.showInfo() # akan menampilkan showInfo yang di superClass, karna subClassnya gak menimpa