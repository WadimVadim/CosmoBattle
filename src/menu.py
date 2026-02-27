#Импорт pygame
import pygame, random, time, sys, pickle
from pygame import mixer
from game import Game

#Размеры окна
ScreenX = 1920
ScreenY = 1080

s = []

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

def Main():
	#Назначение переменных
	bg = [0,0,20]
	running = True
	FPS = 60
	background = pygame.image.load('Sprite/background.png')
	newrecord = 0
	timer = pygame.time.Clock()

	#Размеры окна
	ScreenX = 1920
	ScreenY = 1080

	screen = pygame.display.set_mode([ScreenX, ScreenY])

	return running,FPS,timer,screen,bg,background,newrecord

def Sound_check():
	try:
		#Включение фоновой музыки
		pygame.mixer.music.load('background.mp3')
		pygame.mixer.music.play(loops=-1)
		sound = True
	except BaseException:
		print('Не поддерживаются звуки')
		sound = False

	return sound

def Sound_open():

	#Громкость звука
	with open("Sound.txt", "r") as file:
		vol = file.read()
		vol = float(vol)

	pygame.mixer.music.set_volume(vol)

	return vol

def Sound_edit(vol):
	with open("sound.txt", "w") as file:
		file.write(str(vol))

	return vol

def Flashing_open():
	global Flashing

	#Мерцающее небо
	with open("flashing.txt", "r") as file:
		check = str(file.read())
		if check == 'True':
			Flashing = True
		elif check == 'False':
			Flashing = False

	return Flashing

def Flashing_edit(Flashing):
	with open("flashing.txt", "w") as file:
		file.write(str(Flashing))

	return Flashing


def Zn_background(screen,znX,znY,n,zn,r,g,b,k):
	#Генерация звёздного неба
	if zn == 100:
		znX[random.randint(0, 54)] = random.randint(0, ScreenX)
		znY[random.randint(0, 54)] = random.randint(0, ScreenY)

		r[random.randint(0, 54)] = random.randint(55, 255)
		g[random.randint(0, 54)] = random.randint(55, 255)
		b[random.randint(0, 54)] = random.randint(55, 255)

		zn = 0

	zn += 1

	return znX,znY,n,zn,r,g,b

def Menu_buttons(screen,CB,CT,f):
	#Прямоугольники
	pygame.draw.rect(screen, CB[0], (742, 190, 455, 99))
	pygame.draw.rect(screen, CB[1], (742, 340, 455, 111))
	pygame.draw.rect(screen, CB[2], (712, 490, 529, 112))
	pygame.draw.rect(screen, CB[3], (642, 640, 681, 111))
	pygame.draw.rect(screen, CB[4], (772, 790, 381, 111))

	#Текста
	text = f.render("ИГРАТЬ", False,(CT[0]))
	screen.blit(text, (750, 200))

	text = f.render("ПОМОЩЬ", False,(CT[1]))
	screen.blit(text, (750, 350))

	text = f.render("РЕКОРДЫ", False,(CT[2]))
	screen.blit(text, (720, 500))

	text = f.render("НАСТРОЙКИ", False,(CT[3]))
	screen.blit(text, (650, 650))

	text = f.render("ВЫЙТИ", False,(CT[4]))
	screen.blit(text, (780, 800))

def Back_button(screen,CB):
	f_back = pygame.font.Font('Font/F77 Minecraft.ttf', 100)
	pygame.draw.rect(screen, CB, (765, 790, 381, 111))

	text = f_back.render("НАЗАД", False,(255,255,255))
	screen.blit(text, (775, 795))

def Continue_button(screen,CB):
	f_back = pygame.font.Font('Font/F77 Minecraft.ttf', 100)
	pygame.draw.rect(screen, CB, (575, 790, 760, 111))

	text = f_back.render("ПРОДОЛЖИТЬ", False,(255,255,255))
	screen.blit(text, (585, 795))

def Gameover_button(screen,CB):
	f_text = pygame.font.Font('Font/F77 Minecraft.ttf', 100)

	pygame.draw.rect(screen, CB[0], (705, 720, 460, 111))
	pygame.draw.rect(screen, CB[1], (725, 870, 420, 111))

	text1 = f_text.render("ЗАНОГО", False,(255,255,255))
	text2 = f_text.render("В МЕНЮ", False,(255,255,255))
	screen.blit(text1, (715, 730))
	screen.blit(text2, (735, 880))

def Scale_sound(screen,CS2,vol):
	if vol == 1.0:
		pygame.draw.rect(screen, CS2, (730, 345, 600, 50))

	if vol == 0.8:
		pygame.draw.rect(screen, CS2, (730, 345, 480, 50))

	if vol == 0.6:
		pygame.draw.rect(screen, CS2, (730, 345, 360, 50))

	if vol == 0.4:
		pygame.draw.rect(screen, CS2, (730, 345, 240, 50))

	if vol == 0.2:
		pygame.draw.rect(screen, CS2, (730, 345, 120, 50))

def Menu(znX,znY,n,zn,r,g,b,k):

		#Инициализация pygame
		pygame.init()
		
		running,FPS,timer,screen,bg,background,newrecord = Main()
		Flashing = Flashing_open()
		vol = Sound_open()

		#Проверка, поддерживает ли компьютер звук
		sound = Sound_check()
 
		#Текст
		f = pygame.font.Font('Font/F77 Minecraft.ttf', 100)

		CB = []
		CT = []

		for i in range(5):
			CB.append((56, 56, 56))

		for i in range(5):
			CT.append((255, 255, 255))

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
						#CT[0] = (237,28,36)
						#print(n)
						newrecord = 3
					elif  (x1>=742 and x1<=1197) and (y1>=340 and y1<=451):
						#CT[1] = (237,28,36)
						Help(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing)
					elif  (x1>=712 and x1<=1241) and (y1>=490 and y1<=602):
						#CT[2] = (237,28,36)
						Records(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing)
					elif  (x1>=642 and x1<=1323) and (y1>=640 and y1<=751):
						#CT[3] = (237,28,36)
						Flashing = Options(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing)
					elif  (x1>=772 and x1<=1153) and (y1>=790 and y1<=901):
						#CT[4] = (237,28,36)
						running = False

				elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False

			if newrecord == 1:
				newrecord = NewRecords(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing,place,points_r)
			elif newrecord == 2:
				newrecord = Gameover(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing)
			elif newrecord == 3:
				newrecord,place,points_r = Game(ScreenX,ScreenY,screen,running,FPS,znX,znY,n,zn,r,g,b,k,Flashing,background,bg,newrecord)

			#Фон		
			#Flashing = Flashing_open()
			if Flashing:
				screen.fill(bg)
				znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k)
				for i in range(n):
					font = pygame.font.Font(None, 70)
					text = font.render('*', 251, [r[i],g[i],b[i]])
					screen.blit(text, [znX[i], znY[i]])
			else:
				screen.blit(background,[0,0])

			Menu_buttons(screen,CB,CT,f)

			#Счётчик FPS
			timer.tick(FPS)

			#Обновление содержимого окна
			pygame.display.flip()

		#Выключение игры
		pygame.quit()

def Options(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing):

	vol = Sound_open()

	check = pygame.transform.scale(pygame.image.load('Sprite/check.png'), (50, 50))

	#Текст
	f = pygame.font.Font('Font/F77 Minecraft.ttf', 50)
	f_text = pygame.font.Font('Font/F77 Minecraft.ttf', 80)

	CS = (0,0,100)
	CS2 = (0,0,157)
	CB = (56, 56, 56)

	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			if event.type == pygame.MOUSEMOTION:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					CB = (106, 106, 106)
				else:
					CB = (56, 56, 56)

			elif event.type == pygame.MOUSEBUTTONDOWN:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					return Flashing
				elif  (x1>=1020 and x1<=1070) and (y1>=445 and y1<=445+50):
					if Flashing:
						Flashing = False
						Flashing_edit(Flashing)
					else:
						Flashing = True
						Flashing_edit(Flashing)
			elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False

					
			
			if sound:
				if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
					if vol != 0.0:
						vol -= 0.20
						round(vol,1)	
						pygame.mixer.music.set_volume(vol)
						Sound_edit(vol)

				if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
					if vol != 1:
						vol += 0.20
						round(vol,1)
						Sound_edit(vol)
						pygame.mixer.music.set_volume(vol)

				if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
					vol = 0.0
					Sound_edit(vol)
					pygame.mixer.music.set_volume(vol)

		#Фон
		if Flashing:
			screen.fill(bg)
			znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])

		else:
			screen.blit(background,[0,0])

		text = f_text.render('НАСТРОЙКИ', False,(61,79,182))
		screen.blit(text, (680, 120))

		text = f.render("ЗВУК:", False,(255,255,255))
		screen.blit(text, (560, 350))

		pygame.draw.rect(screen, CS, (730, 345, 600, 50))

		pygame.draw.rect(screen, CS, (1020, 445, 50, 50))

		vol = round(vol,1)

		if Flashing:
			screen.blit(check,(1020,445))

		if sound:
			Scale_sound(screen,CS2,vol)

		text = f.render("МИГАЮЩИЙ ФОН", False,(255,255,255))
		screen.blit(text, (560, 450))

		Back_button(screen,CB)

		#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()

def Help(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing):

	#Текст
	f = pygame.font.Font('Font/F77 Minecraft.ttf', 50)

	CB = (56, 56, 56)

	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			if event.type == pygame.MOUSEMOTION:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					CB = (106, 106, 106)
				else:
					CB = (56, 56, 56)

			elif event.type == pygame.MOUSEBUTTONDOWN:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					return 

			elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False

		#Фон
		if Flashing:
			screen.fill(bg)
			znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])
		else:
			screen.blit(background,[0,0])

		"""
		В данной игре Вам необходимо стрелять ракетой по вражескому объекту, 
		при этом уклоняясь от его пуль и метеоритов.
		За каждое попадание Вы будете получать +1 очко.
		Количество жизней ограничено. Попробуй набрать как можно больше очков!
		"""

		Back_button(screen,CB)

		with open("Help.txt", "r") as file:
			lines = file.readlines()

		pygame.draw.rect(screen, [61,79,182], (635, 155, 710, 185))
		pygame.draw.rect(screen, [0,0,70], (640, 160, 700, 175))

		f3 = pygame.font.Font('Font/F77 Minecraft.ttf', 70)
		to = f3.render("ОПИСАНИЕ:", False,(61,79,182))
		screen.blit(to, (765, 70))
		top = 161
		f3 = pygame.font.Font('Font/F77 Minecraft.ttf', 21)
		dlina=len(lines)#Это количество строк
		for i in range(0,dlina):
			ln=lines[i]
			dl=len(ln)-1 #Удаляем символ конца строки
			ln=ln[0:dl]#Копируем из исходной строки все, кроме символа конца строки
			text_h = f3.render(ln,1, [255,255,255])
			screen.blit(text_h, [650, top] )
			top=top+30# Следующая строка выводится ниже на 20 пикселей

		f3 = pygame.font.Font('Font/F77 Minecraft.ttf', 70)
		to = f3.render("УПРАВЛЕНИЕ:", False,(61,79,182))
		screen.blit(to, (705, 410))

		#Кнопки управления ракетой
		pygame.draw.rect(screen, [61,79,182], (720, 515, 60, 60))
		pygame.draw.rect(screen, [61,79,182], (790, 515, 60, 60))
		pygame.draw.rect(screen, [161,161,161], (725, 520, 50, 50))
		pygame.draw.rect(screen, [161,161,161], (795, 520, 50, 50))

		"""
		#Кнопка выстрела
		pygame.draw.rect(screen, [61,79,182], (725, 550, 150, 60))
		pygame.draw.rect(screen, [161,161,161], (730, 555, 140, 50))
		"""

		#Кнопка пауза	
		pygame.draw.rect(screen, [61,79,182], (720, 605, 100, 60))
		pygame.draw.rect(screen, [161,161,161], (725, 610, 90, 50))

		fb = pygame.font.Font('Font/F77 Minecraft.ttf', 35)
		tb = fb.render("<", False,(0,0,0))
		tb2 = fb.render(">", False,(0,0,0))
		#tb3 = fb.render("SPACE", False,(0,0,0))
		tb4 = fb.render("ESC", False,(0,0,0))
		#screen.blit(tb3,(737, 563))
		screen.blit(tb4, (733, 620))

		#Стрелки
		screen.blit(tb,(730, 530))
		screen.blit(tb2,(823, 530))
		pygame.draw.rect(screen, [0,0,0], (731, 543, 35, 5))
		pygame.draw.rect(screen, [0,0,0], (802, 543, 35, 5))

		fn = pygame.font.Font('Font/F77 Minecraft.ttf', 30)
		to = fn.render("- движение ракеты", False,(255,255,255))
		#to2 = fn.render("- выстрел ракеты", False,(255,255,255))
		to3 = fn.render("- выход из игры", False,(255,255,255))
		screen.blit(to, (910, 620))
		#screen.blit(to2, (950, 570))
		screen.blit(to3, (910, 530))
	
		#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()

def Records(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing):

	#Текст
	f = pygame.font.Font('Font/F77 Minecraft.ttf', 50)
	f_text = pygame.font.Font('Font/F77 Minecraft.ttf', 70)

	CB = (56, 56, 56)


	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			if event.type == pygame.MOUSEMOTION:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					CB = (106, 106, 106)
				else:
					CB = (56, 56, 56)

			elif event.type == pygame.MOUSEBUTTONDOWN:
				(x1,y1)= event.pos
				if  (x1>=765 and x1<=765+381) and (y1>=790 and y1<=790+111):
					return 

			elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False

		#Фон
		if Flashing:
			screen.fill(bg)
			znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])
		else:
			screen.blit(background,[0,0])

		text = f_text.render('ТАБЛИЦА РЕКОРДОВ', False,(61,79,182))
		screen.blit(text, (550, 120))

		Back_button(screen,CB)

		with open("Records.pkl", "rb") as file:
			names = pickle.load(file)

		for i in range(len(names)):
			if i < 5:
				text = f.render(str(names[i]), False,(255,255,255))
				screen.blit(text, (670, 270+70*i))
			else:
				text = f.render(str(names[i]), False,(255,255,255))
				screen.blit(text, (1170, 270+72*(i-5)))
			


	
		#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()


def NewRecords(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing,place,points_r):
	name_key = [ ]
	name = ""
	CB = (56, 56, 56)
	keys = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

	with open("Records.pkl", "rb") as file:
		names = pickle.load(file)

	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			if event.type == pygame.MOUSEMOTION:
				(x1,y1)= event.pos
				if  (x1>=590 and x1<=590+760) and (y1>=790 and y1<=790+111):
					CB = (106, 106, 106)
				else:
					CB = (56, 56, 56)
			elif event.type == pygame.MOUSEBUTTONDOWN:
				(x1,y1)= event.pos
				if  (x1>=590 and x1<=590+760) and (y1>=790 and y1<=790+111):
					for i in name_key:
						name += i
					for i in range(4-place):
						names[4-i] = names[3-i]
						names[(4-i)+5] = names[(3-i)+5]
					names[place] = name 
					names[place+5] = points_r
					with open("Records.pkl", "wb") as file:
						pickle.dump(names, file)

					newrecord = 0

					return newrecord

			elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False
					
			if event.type == pygame.KEYDOWN:
				if int(event.key) in range(97,123):
					#print(keys.index(event.key))
					if len(name_key) <= 12:
						name_key.append(keys[-(97-event.key)])

		#Фон
		if Flashing:
			screen.fill(bg)
			znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])
		else:
			screen.blit(background,[0,0])


		Continue_button(screen,CB)


		f = pygame.font.Font('Font/F77 Minecraft.ttf', 50)
		pygame.draw.rect(screen, (56, 56, 56), (820, 440, 610, 63))

		f_text = pygame.font.Font('Font/F77 Minecraft.ttf', 50)
		text2 = f_text.render("Поздравляем! Вы попали в список рекордов", False,(255,255,255))
		text3 = f_text.render("ВАШЕ ИМЯ:", False,(255,255,255))
		screen.blit(text2, (300, 200))
		screen.blit(text3, (500, 450))

		for i in range(len(name_key)):
			text = f.render(name_key[i], False,(255,255,255))
			screen.blit(text, (860+40*i, 450))



		#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()

def Gameover(znX,znY,n,zn,r,g,b,k,sound,running,FPS,timer,screen,bg,background,Flashing):
	#Текст
	f_over = pygame.font.Font('Font/F77 Minecraft.ttf', 150)

	CB = []

	for i in range(2):
		CB.append((56, 56, 56))

	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			if event.type == pygame.MOUSEMOTION:
				(x1,y1)= event.pos
				if  (x1>=705 and x1<=705+460) and (y1>=720 and y1<=720+111):
					CB[0] = (106, 106, 106)
				elif  (x1>=725 and x1<=725+420) and (y1>=870 and y1<=870+111):
					CB[1] = (106, 106, 106)
				else:
					CB[0] = (56, 56, 56)
					CB[1] = (56, 56, 56)

			elif event.type == pygame.MOUSEBUTTONDOWN:
				(x1,y1)= event.pos
				if  (x1>=705 and x1<=705+460) and (y1>=720 and y1<=720+111):
					newrecord = 3
					return newrecord
				elif  (x1>=725 and x1<=725+420) and (y1>=870 and y1<=870+111):
					newrecord = 0
					return newrecord

			elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False

		#Фон
		if Flashing:
			screen.fill(bg)
			znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])
		else:
			screen.blit(background,[0,0])

		Gameover_button(screen,CB)

		text = f_over.render("ВЫ ПРОИГРАЛИ!", False,(61,79,182))
		screen.blit(text, (300, 200))

		#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()



if __name__ == "__main__":
    Menu(znX,znY,n,zn,r,g,b,k)
