from abc import ABC,abstractmethod

class Button(ABC):

	def __init__(self,set_link): # ini ga wajib dioverride, karna dia tidak dikasi decorator #abstractmethod
		self.link = set_link

	@abstractmethod
	def click(self):
		pass

	@property
	@abstractmethod
	def link(self):
		pass


class PushButton(Button):
	
	def click(self):
		print("Go To: {}".format(self.link)) # self.link ini adalah yang udah digetter dan disetter dibawah.

	@Button.link.setter
	def link(self,input):
		self.__link = input

	@link.getter # tak perlu lagi bikin Button.link, karna diatasnya sudah ada Button.link
	def link(self):
		return self.__link	



tombol1 = PushButton("www.kelasterbuka.id")
tombol1.click()	