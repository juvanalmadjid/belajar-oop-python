class Hero:

    #private class variabel:
    __jumlah = 0;

    def __init__(self,name): 
        self.__name = name
        Hero.__jumlah += 1

    # method ini hanya berlaku untuk objek (karna ada self nya)
    def getJumlah(self):
        return Hero.__jumlah

    # method ini tidak berlaku untuk objek, tapi berlaku untuk class
    def getJumlah1():
        return Hero.__jumlah

    # method static(decorator) nempel ke objek dan class
    @staticmethod # ini adalah decorator, penjelasan ada di bawah
    def getJumlah2():
        return Hero.__jumlah

    @classmethod
    def getJumlah3(cls): # gak harus isi cls, bisa apa aja. Berguna jika semisal kita mengubah nama Classnya (Hero ke Jawara misalnya)
        return cls.__jumlah

sniper = Hero('sniper')
print(Hero.getJumlah2())
rikimaru = Hero('rikimaru')
print(sniper.getJumlah2())
drowranger = Hero('drowranger')
print(Hero.getJumlah3())


# Decorator memiliki arti:
# *Nama fungsi yg ditempel = *Nama Decorator(*Nama fungsi yg ditempel)

# Contoh:

# def Dekorasi():
#     pass

# @Dekorasi
# def Foungsi():
#     pass

# Nah arti dari @Dekorasi adalah:

# Foungsi = Dekorasi(Foungsi)