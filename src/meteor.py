def meteor(ym,xm,speed_m,ScreenX):

	for i in range(len(speed_m)):
		speed_m[i] = random.randint(3, 6)

	if ym[0] >= 950:
		ym[0] = 0
		for i in range(len(xm)):
			xm[0] = random.randint(0, ScreenX)
	else:
		ym[0] += speed_m[0]

	if ym[1] >= 950:
		ym[1] = 0
		for i in range(len(xm)):
			xm[1] = random.randint(0, ScreenX)
	else:
		ym[1] += speed_m[1]

	if ym[2] >= 950:
		ym[2] = 0
		for i in range(len(xm)):
			xm[2] = random.randint(0, ScreenX)
	else:
		ym[2] += speed_m[2]

	if ym[3] >= 950:
		ym[3] = 0
		for i in range(len(xm)):
			xm[3] = random.randint(0, ScreenX)
	else:
		ym[3] += speed_m[3]

	if ym[4] >= 950:
		ym[4] = 0
		for i in range(len(xm)):
			xm[4] = random.randint(0, ScreenX)
	else:
		ym[4] += speed_m[4]

	return ym,xm,speed_m,ScreenX