class Hero: # template/blueprint

# Magic Key-nya = def __init__(self): , method yang dijalankan secara otomatis
    def __init__(self, inputedName, inputedHealth,inputedPower, inputedArmor):
# self adalah hero itu sendiri seperti hero1, hero2, dst. Tapi ga harus di isi self, bisa apa aja
     self.name = inputedName
     self.health = inputedHealth
     self.power = inputedPower
     self.armor = inputedArmor


hero1 = Hero("sniper",100, 10, 4)
hero2 = Hero("mirana",100, 15, 1)
hero3 = Hero("ucup",1000, 100, 0)

print(hero1.__dict__) # __dict__ untuk melihat semua atributnya, dan berbentuk dictionary
print(hero1.name) # untuk memanggil 1 atribut aja(name), kayak make key di dict
print(hero2.__dict__)
print(hero3.__dict__)