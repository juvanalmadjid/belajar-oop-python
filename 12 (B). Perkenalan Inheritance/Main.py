				# Inheritance
# berarti: sebuah class dapat mewarisi(inherit) atribut dan method dari class lain
# kerjanya: membuat class baru berdasarkan class yang sudah ada, sehingga tidak perlu menulis ulang kode yang sama.

class Hero:

	def __init__(self,name,health):
		self.name = name
		self.health = health

# rumus = class subClass(superClass):
class Hero_intelligent(Hero): 
	pass # pass karna tidak ada modifikasi di sini, jadinya ikut attribute superClass

class Hero_strength(Hero):
	pass

lina = Hero('lina',100)
techies = Hero_intelligent('techies',50)
axe = Hero_strength('axe',200)

print(lina.name)
print(techies.name)
print(axe.name)