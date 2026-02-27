#Импорт pygame
import pygame, random, time, sys
from game import Game

def Menu():
		with open("sound.txt", "r") as file:
			vol = file.read()
			file.close()

		#---const---

		#Размеры окна
		ScreenX = 1920
		ScreenY = 1080

		screen = pygame.display.set_mode([ScreenX, ScreenY])

		#Инициализация pygame
		pygame.init()

		"""
		#Включение фоновой музыки
		pygame.mixer.music.load('background.mp3')
		pygame.mixer.music.play(loops=-1)
		"""
 
		#Назначение переменных
		running = True
		FPS = 60
		timer = pygame.time.Clock()

		#Текст
		f = pygame.font.Font('Font/F77 Minecraft.ttf', 100)

		CB = []
		CT = []

		for i in range(5):
			CB.append((56, 56, 56))

		for i in range(5):
			CT.append((255, 255, 255))

		#Переменные для звёздного неба
		znX = [] #список для звёздного неба Y
		znY = [] #список для звёздного неба X
		n = 55 #Количество звёзд
		zn = 0 
		r = []
		g = []
		b = []

		k = 0 

		for i in range(n):
			znX.append(random.randint(0, ScreenX))
			znY.append(random.randint(0, ScreenY))
			r.append(random.randint(55, 255))
			g.append(random.randint(55, 255))
			b.append(random.randint(55, 255))

		#Основной цикл
		while running:
			for event in pygame.event.get():
				#Контроль выключения игры
				if event.type == pygame.QUIT:
					running = False

				if event.type == pygame.MOUSEMOTION:
					(x1,y1)= event.pos
					if  (x1>=742 and x1<=1197) and (y1>=190 and y1<=289):
						CB[0] = (106, 106, 106)
					elif  (x1>=742 and x1<=1197) and (y1>=340 and y1<=451):
						CB[1] = (106, 106, 106)
					elif  (x1>=712 and x1<=1241) and (y1>=490 and y1<=602):
						CB[2] = (106, 106, 106)
					elif  (x1>=642 and x1<=1323) and (y1>=640 and y1<=751):
						CB[3] = (106, 106, 106)
					elif  (x1>=772 and x1<=1153) and (y1>=790 and y1<=901):
						CB[4] = (106, 106, 106)
					else:
						CB[0] = (56, 56, 56)
						CB[1] = (56, 56, 56)
						CB[2] = (56, 56, 56)
						CB[3] = (56, 56, 56)
						CB[4] = (56, 56, 56)

				elif event.type == pygame.MOUSEBUTTONDOWN:
					(x1,y1)= event.pos
					if  (x1>=742 and x1<=1197) and (y1>=190 and y1<=289):
						CT[0] = (237,28,36)
						Game(ScreenX, ScreenY, screen, running, FPS)
					elif  (x1>=742 and x1<=1197) and (y1>=340 and y1<=451):
						CT[1] = (237,28,36)
					elif  (x1>=712 and x1<=1241) and (y1>=490 and y1<=602):
						CT[2] = (237,28,36)
					elif  (x1>=642 and x1<=1323) and (y1>=640 and y1<=751):
						CT[3] = (237,28,36)
						#Options(ScreenX, ScreenY, screen, running, FPS, znX,znY,n,zn,r,g,b,k)
					elif  (x1>=772 and x1<=1153) and (y1>=790 and y1<=901):
						CT[4] = (237,28,36)
						running = False
	 
			"""
			pygame.draw.rect(screen, CB1, (742, 190, 455, 99))
			pygame.draw.rect(screen, CB2, (742, 340, 455, 111))
			pygame.draw.rect(screen, CB3, (712, 490, 529, 112))
			pygame.draw.rect(screen, CB4, (642, 640, 681, 111))
			pygame.draw.rect(screen, CB5, (772, 790, 381, 111))		
			"""

			#Фон

			bg = [0,0,20]
			screen.fill(bg)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])

			#Генерация звёздного неба
			if zn == 100:
				znX[random.randint(0, 54)] = random.randint(0, ScreenX)
				znY[random.randint(0, 54)] = random.randint(0, ScreenY)

				r[random.randint(0, 54)] = random.randint(55, 255)
				g[random.randint(0, 54)] = random.randint(55, 255)
				b[random.randint(0, 54)] = random.randint(55, 255)

				zn = 0

			zn += 1111

			#Счётчик FPS
			timer.tick(FPS)

			#Обновление содержимого окна
			pygame.display.flip()

		#Выключение игры
		pygame.quit()

"""
def Options(ScreenX, ScreenY, screen, running, FPS, znX,znY,n,zn,r,g,b,k):

	with open("sound.txt", "r") as file:
		vol = float(file.read())
		file.close()

	timer = pygame.time.Clock()

	#Текст
	f = pygame.font.Font('Font/F77 Minecraft.ttf', 50)

	CS = (0,0,100)
	CS2 = (0,0,157)
	CB = (56, 56, 56)

	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
				if vol != 0.0:
					vol -= 0.20
					round(vol,1)	
					pygame.mixer.music.set_volume(vol)

			if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
				if vol != 1:
					vol += 0.20
					round(vol,1)
					pygame.mixer.music.set_volume(vol)

			if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
				vol = 0.0
				pygame.mixer.music.set_volume(vol)

			if event.type == pygame.MOUSEMOTION:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					CB = (106, 106, 106)
				else:
					CB = (56, 56, 56)

			if event.type == pygame.MOUSEBUTTONDOWN:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					Menu()

		file = open('sound.txt')
		vol = float(file.read(1))
		file.close()

		#Фон
		bg = [0,0,20]
		screen.fill(bg)
		for i in range(n):
			font = pygame.font.Font(None, 70)
			text = font.render('*', 251, [r[i],g[i],b[i]])
			screen.blit(text, [znX[i], znY[i]])

		#Генерация звёздного неба
		if zn == 100:
			znX[random.randint(0, 54)] = random.randint(0, ScreenX)
			znY[random.randint(0, 54)] = random.randint(0, ScreenY)

			r[random.randint(0, 54)] = random.randint(55, 255)
			g[random.randint(0, 54)] = random.randint(55, 255)
			b[random.randint(0, 54)] = random.randint(55, 255)

			zn = 0

		zn += 1

		text = f.render("ЗВУК:", False,(255,255,255))
		screen.blit(text, (560, 200))

		pygame.draw.rect(screen, CS, (730, 195, 600, 50))

		vol = round(vol,1)

		with open("sound.txt", "w") as file:
			file.write(str(vol))
			file.close()

		if vol == 1.0:
			pygame.draw.rect(screen, CS2, (730, 195, 600, 50))

		if vol == 0.8:
			pygame.draw.rect(screen, CS2, (730, 195, 480, 50))

		if vol == 0.6:
			pygame.draw.rect(screen, CS2, (730, 195, 360, 50))

		if vol == 0.4:
			pygame.draw.rect(screen, CS2, (730, 195, 240, 50))

		if vol == 0.2:
			pygame.draw.rect(screen, CS2, (730, 195, 120, 50))

		pygame.draw.rect(screen, CB, (765, 790, 381, 111))

		f2 = pygame.font.Font('Font/F77 Minecraft.ttf', 100)
		text = f2.render("НАЗАД", False,(255,255,255))
		screen.blit(text, (775, 795))

		text = f.render("НАЗАД", False,(CT[4]))
		screen.blit(text, (780, 800))

	#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()
"""


if __name__ == "__main__":
    Menu()