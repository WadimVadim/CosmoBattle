"""
def shot(discharge,xb,yb,xr,yr,bullet):
	if discharge == False:
		yb = (yr-10)
		xb = xr+88
		screen.blit(bullet, [xb,yb])
		discharge = True
	return discharge,xb,yb,xr,yr,bullet

def discharge()
"""

#Передвижение вправо
def right(xr,speed_r):
	xr += speed_r
	return xr

#Передвижение влево
def left(xr,speed_r):
	xr -= speed_r
	return xr

i = 10
def a():
    global i
    i = 2
a() # i вместо 10 равно 2. 

print(i)