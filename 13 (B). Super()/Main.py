			# super()
# digunakan untuk mengakses class induk(parent class/super class) dari dalam class turunan(child class/subclass)
# super() lebih praktis ketika suatu waktu nama superClass berubah. misal dari Hero ke Pahlawan

class Hero:
	def __init__(self,name,health):
		self.name = name
		self.health = health

	def showInfo(self):
		print ("{} dengan health: {}".format(self.name,self.health)) # di sini ada perintah print, makanya muncul di terminal

class Hero_intelligent(Hero):
	def __init__(self,name):
		#Hero.__init__(self, name, 100) # ini .__init__ dari yang superclass, self, name ikut parameter __ini__ subClass.
		super().__init__(name, 100) # super(), artinya mengambil dari superClass. Sama aja dengan Hero.__init__, cuma gak perlu lagi pakai self
		super().showInfo()

class Hero_strength(Hero):
	def __init__(self,name):
		super().__init__(name, 200)
		super().showInfo() # Sama aja dengan:
		# Hero.showInfo(self), # cuma ini pakai self
		# dan kalau Hero berubah Pahlawan, harus ubah jadi Pahlawan.showInfo(self)

lina = Hero_intelligent('lina')
axe = Hero_strength('axe')