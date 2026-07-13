                           # Method Resolution Order
# Artinya Method dijalankan sesuai urutan, 
# dimulai dari: subclas, lalu ke SuperClass sesuai urutan di parameter

class A:
	
	def show(self):
		print("ini adalah show A")

class B:

	def show(self):
		print("ini adalah show B")

class C(B,A): # urutannya adalah C, B, A
    
	# def show(self):
		# print("ini adalah show C") # akan menampilakan ini, krna ini urutan pertama
	pass
    
	

objek = C()
objek.show() # menampilkan show B, karena urutan SuperClass-nya yang B dulu di parameter
# help(objek) # ini untuk lihat urutannya
# print(C.mro()) # ini juga untuk liat urutannya