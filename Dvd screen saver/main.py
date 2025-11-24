import random
import pygame

move_left = True
move_down = True
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock
running = True
index = 1
R, G, B = 200, 100, 50
x = random.randint(0, 1200)
y = random.randint(0, 650)


def color_change():
    global R, G, B
    R = random.randint(0, 255)
    G = random.randint(0, 255)
    B = random.randint(0, 255)


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill('Black')
    rect = pygame.draw.rect(screen, (R, G, B), [x, y, 70, 40], 100)

    if move_left == True:
        x -= 0.5
        if x <= 0:
            move_left = False
            color_change()
    if move_left == False:
        x += 0.5
        if x >= 1210:
            move_left = True
            color_change()
    if move_down == True:
        y += 0.5
        if y >= 680:
            move_down = False
            color_change()
    if move_down == False:
        y -= 0.5
        if y <= 0:
            move_down = True
            color_change()
    pygame.display.update()
clock.tick(60)
