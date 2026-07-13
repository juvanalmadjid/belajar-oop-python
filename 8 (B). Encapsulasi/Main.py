                        # Encapsulasi
# apa itu?
# 1. Membuat semua variabel menjadi private
# 2. Untuk mendapatkan datanya menggunakan Getter, dan Setter untuk mensettingnya

class Hero:
		
    def __init__(self,name,health,attackPower):
        self.__name = name
        self.__health = health
        self.__attPower = attackPower

	# Getter
    def getName(self):
        return self.__name

    def getHealth(self):
        return self.__health
    
    def getPower(self):
        return self.__attPower
	

	# Setter
    def diserang(self,serangPower):
        self.__health -= serangPower

    def setAttPower(self,nilaibaru):
        self.__attPower = nilaibaru

# awal dari game
earthshaker = Hero("earthshaker",50, 5)

# game berjalan

print(earthshaker.getName()) # jika memakai print(earthshaker.__name) akan error
print(earthshaker.getHealth())
earthshaker.diserang(5)
print(earthshaker.getHealth())
earthshaker.setAttPower(100)
print(earthshaker.getPower())