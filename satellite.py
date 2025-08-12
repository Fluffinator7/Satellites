import random, pgzrun, pyautogui

WIDTH, HEIGHT = pyautogui.size()
print(pyautogui.size())

num = random.randint(5, 10)
satellites = []
for i in range(num):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    s = Actor('satellite.png', (x, y))
    satellites.append(s)

def draw():
    screen.blit('space-image.png', (0, 0))
    for i,s in enumerate(satellites) :
        s.draw()
        screen.draw.text(i, (s.x, s.y), color='white', fontsize=20, anchor=(0.5, 0.5))

pgzrun.go()