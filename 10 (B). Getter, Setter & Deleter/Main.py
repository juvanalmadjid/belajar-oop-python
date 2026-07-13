class Hero:

	def __init__(self, name, health, armor):
		self.name = name
		self.__health = health
		self.__armor = armor
		#self.info = "name {} : \n\thealth: {}".format(self.name,self.__health)
		# di atas ini tidak akan update ketika kita mengubah datanya, beda dengan property itu akan update.

	@property # memungkinkan sebuah method diperlakukan seperti attribute (variabel)
	def info(self): # ga perlu lagi manggilnya pakai (), langusng aja .info
		return "name {} : \n\thealth: {}".format(self.name,self.__health)

	@property
	def armor(self):
		pass

	@armor.getter
	def armor(self):
		return self.__armor

	@armor.setter
	def armor(self, input):
		self.__armor = input

	@armor.deleter
	def armor(self):
		print('--armor didelete--')
		self.__armor = None

sniper = Hero('sniper',100,10)

print('merubah info')
print(sniper.info) # ga bisa dia dipakai sniper.info(), akan error dia
sniper.name = 'dadang'
print(sniper.info) # kalau ga pakai property, alias instance variabel aja. namanya ga akan update menjadi dadang.

print('getter dan setter untuk __armor:')
print(sniper.armor)
sniper.armor = 50 # ga perlu lagi pakai sniper.armor(50), karna dia udah jadi property, jadi kayak variabel biasa
print(sniper.armor)

# cara deletenya gini aja, karna python udah memahami.
del sniper.armor
print(sniper.__dict__)