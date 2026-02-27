#Импорт pygame
import pygame, random, time, pickle

def Zn_background(screen,znX,znY,n,zn,r,g,b,k,ScreenX,ScreenY):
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


def Game(ScreenX,ScreenY,screen,running,FPS,znX,znY,n,zn,r,g,b,k,Flashing,background,bg,newrecord):
	#print('game: ' + str(n))

	#from menu import Menu

	timer = pygame.time.Clock()

	right = False #Изначальное движения вправо по X нет
	left = False #Изначальное движения влево по X нет

	#Загрузка изображений 
	rocket = pygame.image.load('Sprite/rocket.png')
	hp = pygame.image.load('Sprite/hp.png')
	meteor = pygame.image.load('Sprite/meteor.png')
	bullet = pygame.image.load('Sprite/bullet.png')
	nlo = pygame.image.load('Sprite/nlo.png')
	bullet_nlo = pygame.image.load('Sprite/bullet_nlo.png')

	#Загрузка шрифта
	f = pygame.font.Font('Font/pico-8.ttf', 30)

	"""
	#Переменные для звёздного неба
	znX = [] #список для звёздного неба Y
	znY = [] #список для звёздного неба X
	n = 55 #Количество звёзд
	zn = 0 
	r = []
	g = []
	b = []
	"""

	k = 0
	f_r = 0
	if Flashing:
		sc = 20
	else:
		sc = 10

	for i in range(n):
		znX.append(random.randint(0, ScreenX))
		znY.append(random.randint(0, ScreenY))
		r.append(random.randint(55, 255))
		g.append(random.randint(55, 255))
		b.append(random.randint(55, 255))

	#---variables---

	discharge = gameover1 = gameover2 = hit = shot_v = shot_v2 = flicker_r = False 
	shot = spawn = over = hit2 = vrag = True

	"""
	shot - Выстрел
	discharge - Полёт пули
	spawn - Генерация объектов
	gameover1 - Окончание игры 1
	gameover2 - Окончание игры 2
	over - Доп. переменная окончание игры
	"""

	xr = 500 #Движение ракеты по X
	yr = 700 #Движение ракеты по Y
	xm = [0,0,0,0,0]
	ym = [950,950,950,950,950] #Движение метеорита по Y
	yb = (yr-10) #Движение пули ракеты по X
	xb = xr+88 #Движение пули ракеты по Y
	yv = xv = 100 #Движение врага по X и Y
	xvb1 = xv+145 #Движение первой пули врага по X
	yvb1 = yv+106 #Движение первой пули врага по Y
	xvb2 = xv+250 #Движение второй пули врага по X
	yvb2 = yv+106 #Движение второй пули врага по Y

	speed_r = sc #Скорость ракеты
	speed_m = [0,0,0,0,0] #Скорость метеоритов
	speed_b = sc*3 #Скорость пули ракеты
	speed_v = sc #Скорость врага
	speed_bv = sc #Скорость пули врага

	hp_r = 3 #Жизни ракеты
	hp_v = 3 #Жизни врага

	points = 0 #Очки

	#Основной цикл
	while running:
		for event in pygame.event.get():
			#Контроль выключения игры
			if event.type == pygame.QUIT:
				running = False

			#Управление ракетой
			elif event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
				left = True 

			elif event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
				right = True

			#elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
				#shot = True

			elif event.type == pygame.KEYUP and event.key == pygame.K_RIGHT:
				right = False

			elif event.type == pygame.KEYUP and event.key == pygame.K_LEFT:
				left = False

			#elif event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
				#shot = False

			elif event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
					running = False

		#Фон
		if Flashing:
			screen.fill(bg)
			znX,znY,n,zn,r,g,b = Zn_background(screen,znX,znY,n,zn,r,g,b,k,ScreenX,ScreenY)
			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])
		else:
			screen.blit(background,[0,0])

		if spawn:

			for i in range(len(speed_m)): 
				speed_m[i] = random.randint(6, 12)

			if ym[0] >= 950:
				ym[0] = 0
				for i in range(len(xm)):
					xm[0] = random.randint(48, ScreenX-48)
			else:
				ym[0] += speed_m[0]

			if ym[1] >= 950:
				ym[1] = 0
				for i in range(len(xm)):
					xm[1] = random.randint(48, ScreenX-48)
			else:
				ym[1] += speed_m[1]

			if ym[2] >= 950:
				ym[2] = 0
				for i in range(len(xm)):
					xm[2] = random.randint(48, ScreenX-48)
			else:
				ym[2] += speed_m[2]

			if ym[3] >= 950:
				ym[3] = 0
				for i in range(len(xm)):
					xm[3] = random.randint(48, ScreenX-48)
			else:
				ym[3] += speed_m[3]

			if ym[4] >= 950:
				ym[4] = 0
				for i in range(len(xm)):
					xm[4] = random.randint(48, ScreenX-48)
			else:
				ym[4] += speed_m[4]

			if gameover1 or gameover2:
				if over:
					hp_r -= 1
					over = False
					flicker_r = True 
			else:
				over = True

			if hit:
				if hit2:
					hp_v -= 1
					points += 1
					hit2 = vrag = False
			else:
				hit2 = vrag = True
				

			#Движение врага должно стремится у xr
			if discharge:

				#Контроль столкновения пули и метеорита
				for i in range(len(xm)):
					if (xb >= xm[i] and xb <= xm[i]+96) and (ym[i]+123 >= yb and ym[i] <= yb):
						xm[i] = 1500
						ym[i] = 1500

				#Контроль столкновения пули и врага
				if (xb >= xv and xb <= xv+309) and (yv+125 >= yb and yv <= yb):
					hit = True
				else:
					hit = False

			else:
				"""
				if xr-110>xv:
					speed_v = 7
					xv += speed_v

				elif xr-10<xv:
					speed_v = -7
					xv += speed_v

				k = 1
				"""

			if xv >= 1611:
				speed_v = -speed_v
			if xv <= 0:
				speed_v = -(speed_v)
			xv += speed_v
			

			#Движение ракеты
			if right:
				xr += speed_r

			if left:
				xr -= speed_r

			#Граница ракеты
			if xr <= 0:
				xr += sc
			elif xr >= (1920-192):
				xr += sc
			else:
				speed_r = sc

			"""
			if points == 93:
				hp_r -= 1

			if points == 86:
				hp_r -= 1
			"""

			#Отображение

			"""
			font = pygame.font.Font(None, 70)
			text = font.render('*', 251, [r[i],g[i],b[i]])
			screen.blit(text, [znX[i], znY[i]])

			for i in range(n):
				font = pygame.font.Font(None, 70)
				text = font.render('*', 251, [r[i],g[i],b[i]])
				screen.blit(text, [znX[i], znY[i]])
			"""

			#Отображение жизней
			if hp_r == 3:
				screen.blit(hp,[100,100])
				screen.blit(hp,[140,100])
				screen.blit(hp,[180,100])
			elif hp_r == 2:
				screen.blit(hp,[100,100])
				screen.blit(hp,[140,100])
			elif hp_r == 1:
				screen.blit(hp,[100,100])
			else:
				with open("Records.pkl", "rb") as file:
					names = pickle.load(file)

					for i in range(len(names)):
						if not i < 5:
							if points > int(names[i]):
								newrecord = 1
								place = i-5
								points_r = points
								break
							else:
								newrecord = 2
								place = 100
								points_r = 0

				return newrecord,place,points_r
			#Объекты
			if flicker_r:
				if f_r != 50:
					if f_r % 10 == 0:
						screen.blit(rocket, [xr,yr])
				else:
					f_r = 0
					flicker_r = False
				f_r += 1

			else:
				screen.blit(rocket, [xr,yr])
			screen.blit(meteor, [xm[0],ym[0]])
			screen.blit(meteor, [xm[1],ym[1]])
			screen.blit(meteor, [xm[2],ym[2]])
			screen.blit(meteor, [xm[3],ym[3]])
			screen.blit(meteor, [xm[4],ym[4]])
			if vrag:
				screen.blit(bullet_nlo, [xvb1,yvb1])
				screen.blit(nlo, [xv,yv])
				
			text = f.render("ОЧКИ:", False,(61,79,182))
			text_p = f.render(str(points), False,(255, 255, 255))
			screen.blit(text, (100, 50)) 
			screen.blit(text_p,(250, 50))

			if hit:
				text = f.render("+1", False,(255, 255, 255))
				screen.blit(text, (xb, yb))

			#Стрельба врага
			if xr == xv:
				shot_v = True

			if shot_v:
				if yvb1 <= 900:
					yvb1 += speed_bv
				else:
					shot_v = False
			else:
				xvb1 = xv+145
				yvb1 = yv+50

			"""
			#Генерация звёздного неба
			if zn == 100:
				znX[random.randint(0, 54)] = random.randint(0, ScreenX)
				znY[random.randint(0, 54)] = random.randint(0, ScreenY)

				r[random.randint(0, 54)] = random.randint(55, 255)
				g[random.randint(0, 54)] = random.randint(55, 255)
				b[random.randint(0, 54)] = random.randint(55, 255)

				zn = 0

			zn += 1
			"""

			#Выстрел
			if shot:
				if discharge == False:
					yb = (yr-10)
					xb = xr+88
					screen.blit(bullet, [xb,yb])
					discharge = True

			if discharge:
				if yb <= 50:
					discharge = False
				else:
					yb -= speed_b
				screen.blit(bullet, [xb,yb])

			#Перезарядка

			#Контроль столкновения первой пули врага и ракеты
			if (xr+88 <= xvb1+22 and xr+103 >= xvb1) and (yvb1+38 >= yr) or (xr+64 <= xvb1+22 and xr+127 >= xvb1) and (yvb1+38 >= yr+96) or (xr <= xvb1+22 and xr+191 >= xvb1) and (yvb1+38 >= yr+216):
				gameover1 = True
				shot_v = False
			else:
				gameover1 = False


			#Контроль столкновения метеорита и ракеты
			for i in range(len(xm)):
				if (xr+88 <= xm[i]+36 and xr+103 >= xm[i]+11) and (ym[i]+123 >= yr) or (xr+64 <= xm[i]+36 and xr+127 >= xm[i]+11) and (ym[i]+123 >= yr+96) or (xr <= xm[i]+36 and xr+191 >= xm[i]+11) and (ym[i]+123 >= yr+216):
					gameover2 = True
					xm[i] = 1500
					ym[i] = 1500
					break
				else:
					gameover2 = False
			

		#Счётчик FPS
		timer.tick(FPS)

		#Обновление содержимого окна
		pygame.display.flip()

	#Выключение игры
	pygame.quit()
