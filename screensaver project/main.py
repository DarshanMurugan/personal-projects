import pygame
pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock
running = True
move_left1 = True
move_down1 = True
move_left2 = False
move_down2 = False
y1= 550
x1 = 250
x2 = 650
y2 = 300
turn = 0
circle1 = pygame.draw.circle(screen,'white',[0,0],25)
circle2 = pygame.draw.circle(screen,'white',[0,0],25)
def movement(x,y,move_down,move_left,speed,circ_num):
    circle = pygame.draw.circle(screen,(200,100,50),[x,y],25)
    global x1 , x2 , y1 , y2
    global move_left1 , move_down1, move_left2, move_down2
    global circle1, circle2
    if move_left == True:
        x -= speed
        if x <= 0:
            move_left = False
    if move_left == False:
        x += speed
        if x >= 1210:
            move_left = True
    if move_down == True:
        y += speed
        if y >= 680:
            move_down = False
    if move_down == False:
        y -= speed
        if y <= 0:
            move_down = True
    if circ_num == 1:
        x1 = x
        y1 = y
        move_left1 = move_left
        move_down1 = move_down
        circle1 = circle
    if circ_num == 2:
        x2 = x
        y2 = y
        move_down2 = move_down
        move_left2 = move_left
        circle2 = circle


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill('Black')
    movement(x1, y1, move_down1, move_left1, 0.5,1)
    movement(x2, y2, move_down2, move_left2, 1, 2)


    if circle1.colliderect(circle2):
        turn = 1
    if turn == 1:
        if move_down1 == True:
            move_down1 = False
            move_down2 = True
            move_left1 = False
            move_left2 = True
        if move_down1 == False:
            move_down1 =True
            move_down2 = False
            move_left1 = True
            move_left2 = False
        turn = 0





    pygame.display.update()

clock.tick(60)





