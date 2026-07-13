                    # Diamond Problem

class A:
	
	def show(self):
		print("ini adalah show A")

class B(A):
	
	def show(self):
		print("ini adalah show B")

class C(A):
	
	def show(self):
		print("ini adalah show C")

class D(B,C): #  Sama juga seperti sebelumnya, dieksekusi sesuai urutannya: D, B, C
	pass

objek = D()
objek.show()
# help(objek)