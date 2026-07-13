class Mangga:

	#Magic Method = Keyword yang sudah ada di python
	
# 1. _init__
	def __init__(self,nama,jumlah):
		self.nama = nama
		self.jumlah = jumlah

# 2. __repr__
 # biasanya dipakai saat program belum jadi (Debugging).
 # untuk menentukan apa yang ditampilkan saat python ingin 'mewakili' objek tersebut.
	def __repr__(self):
		return "Debug - Mangga: {} dengan jumlah: {}".format(self.nama,self.jumlah) # akan muncul ini saat print(belanja1).

# 3. __str__
 # sama aja dengan __repr__, kalau __repr__ ditujukan untuk programmer, maka __str__ ditujukan untuk manusia(user).
 # Biasanya dipakai ketika program sudah jadi.
 # untuk menentukan teks apa yang ditampilkan ketika objek di-print.
	def __str__(self):
		return "Mangga: {} dengan jumlah: {}".format(self.nama,self.jumlah)

# 4. __add__
 # adalah dunder Method yang dipanggil ketika operator + digunakan pada objek.
	def __add__(self,objek):
		return self.jumlah + objek.jumlah
	
# 5. __dict__
 # biasanya menampilkan atribut, tapi bisa dicustom dengan Override
	@property # agar dipanggil __dict__ saja. Kalau ga pakai property, memanggilnya harus __dict__()
	def __dict__(self):
		return "objek ini mempunyai nama dan jumlah"


belanja1 = Mangga("arumanis",10)
belanja2 = Mangga("mana lagi",30)
belanja3 = [belanja1]
belanja4 = [belanja2]

print(belanja1) # akan memanggil __str__ terlebih dahulu, 
print(belanja3) # beda kalau list, akan mengutamakan __repr__

# untuk khusus memanggil __repr__ nya:
print(repr(belanja2))

# untuk khusus memanggil _str__:
print(str(belanja4)) # tapi ketika List dipaksa manggil str, tetap memanggil __repr__

print("Totalnya", belanja1 + belanja2)
print(belanja1.__dict__)