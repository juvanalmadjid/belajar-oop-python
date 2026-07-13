							# Abstract Class
					  # abc = abstract base class

# Adalah Class yang tidak dimaksudkan untuk dibuat objek secara langsung, artinya tidak punya instance objek.
# Tujuan utamanya adalah menjadi kerangka (template/blueprint) bagi class-class turnannya.

from abc import ABC, abstractmethod # harus import, ABC dan abstracmethod. Keduanya punya fungsi berbeda tetapi saling berkaitan.

class Button(ABC): # untuk memberi tahu python bahwa ini abstact class

	@abstractmethod # artinya memberi tahu python kalau method ini harus di override oleh subclass
	def click(self):
		pass

class PushButton(Button): # walaupun dia inherit, tapi dia ga bisa mengambil method dari superclass
	
	def click(self): # ini harus dibuat, untuk mengoveride. jika tidak dibuat akan error.
		print("push button click")

class RadioButton(Button):

	def click(self): # boleh menambah method lain setelah semua method(yg wajib) dioverride
		print("radio button click")
	

tombol1 = PushButton()
tombol2 = RadioButton()

tombol1.click()
tombol2.click()