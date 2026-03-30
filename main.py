import sys, os
from colorama import init as colorama_init
from colorama import Fore, Back, Style
colorama_init(autoreset=True)



WIDTH, HEIGHT = 60, 50
field = [[f'{Fore.BLACK}{Style.BRIGHT}.{Style.RESET_ALL}' for x in range(WIDTH)] for y in range(HEIGHT)]
all_boxes = []



def cls():
	pass

def draw():
	for y in range(len(field)):
		for x in range(len(field[0])):
			print(field[y][x], end='')
		print()



class Box(object):
	def __init__(self, x=0, y=0, width=10, height=10, title='Untitled'):
		self.x = x
		self.y = y
		self.width = width
		self.height = height
		self.title = title
		self.content = ''
		all_boxes.append(self)

	def draw(self):
		self.drawBorder()
		self.drawTitle()
		self.drawContent()

	def drawBorder(self):
		field[self.y][self.x] = f'{Fore.BLACK}{Style.BRIGHT}┌{Style.RESET_ALL}'
		field[self.y][self.x + self.width -1] = f'{Fore.BLACK}{Style.BRIGHT}┐{Style.RESET_ALL}'
		field[self.y + self.height - 1][self.x] = f'{Fore.BLACK}{Style.BRIGHT}└{Style.RESET_ALL}'
		field[self.y + self.height - 1][self.x + self.width -1] = f'{Fore.BLACK}{Style.BRIGHT}┘{Style.RESET_ALL}'
		for i in range(self.width - 2):
			field[self.y][self.x + i + 1] = f'{Fore.BLACK}{Style.BRIGHT}─{Style.RESET_ALL}'
			field[self.y + self.height - 1][self.x + i + 1] = f'{Fore.BLACK}{Style.BRIGHT}─{Style.RESET_ALL}'
		for j in range(self.height - 2):
			field[self.y + j + 1][self.x] = f'{Fore.BLACK}{Style.BRIGHT}│{Style.RESET_ALL}'
			field[self.y + j + 1][self.x + self.width - 1] = f'{Fore.BLACK}{Style.BRIGHT}│{Style.RESET_ALL}'
		for y in range(self.height - 2):
			for x in range(self.width - 2):
				field[self.y + y + 1][self.x + x + 1] = ' '

	def drawTitle(self):
		if len(self.title) <= self.width - 2:
			for i, letter in enumerate(self.title):
				field[self.y][self.x + i + 1] = f'{Fore.BLACK}{Style.BRIGHT}{letter}{Style.RESET_ALL}'

	def drawContent(self):
		if len(self.content) <= self.width - 2:
			for i, letter in enumerate(self.content):
				field[self.y+1][self.x + i + 1] = f'{letter}'



myWindow1 = Box(16, 1, 10, 4, 'wind 1')
myWindow2 = Box(1, 1, width=15, title='wind 2')
myWindow3 = Box(17, 5, 10, 6, 'wind 3')
myWindow4 = Box(1, 11, 20, title='wind 4')
myWindow5 = Box(27, 2, 30, 20)
newWindow = Box(5, 21, 10, 5)

myWindow2.content = 'Text example.'
myWindow5.content = 'Пример текста на русском'

for obj in all_boxes:
	obj.draw()

draw()