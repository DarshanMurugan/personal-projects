import random

import pygame
import math
import time


class Shape:
    def __init__(self, shape, r_class, c_class):
        # self.shape = shape
        self.r_class = r_class
        self.c_class = c_class
        self.shape = shape

    def draw(self):
        global gravity
        global iscollided
        global hit_ground
        global appgravity
        global collided_row_num
        global collided_column_num

        if self.shape == 'left_L_shape':

            cf = self.c_class
            rf = self.r_class

            Left_L_list.append(b_block.get_rect(topleft=(cf * 40, rf * 40)))
            Left_L_list.append(b_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            Left_L_list.append(b_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            Left_L_list.append(b_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))

            for blu_rect in Left_L_list:
                screen.blit(b_block, blu_rect)
                rect_list.append(blu_rect)
            Left_L_list.clear()

        if self.shape == 'left_L_shape':
            cf = self.c_class
            rf = self.r_class

            Left_L_list.append(b_block.get_rect(topleft=(cf * 40, rf * 40)))
            Left_L_list.append(b_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            Left_L_list.append(b_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            Left_L_list.append(b_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))

            for blu_rect in Left_L_list:
                screen.blit(b_block, blu_rect)
                rect_list.append(blu_rect)

            Left_L_list.clear()


        if self.shape == 'right_l':
            cf = self.c_class
            rf = self.r_class

            Right_L_list.append(o_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            Right_L_list.append(o_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            Right_L_list.append(o_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))
            Right_L_list.append(o_block.get_rect(topleft=((cf + 2) * 40, rf * 40)))

            for ora_rect in Right_L_list:
                screen.blit(o_block, ora_rect)
                rect_list.append(ora_rect)

            Right_L_list.clear()


        if self.shape == 'line':
            cf = self.c_class
            rf = self.r_class

            line_list.append(b_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            line_list.append(b_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            line_list.append(b_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))
            line_list.append(b_block.get_rect(topleft=((cf + 3) * 40, (rf + 1) * 40)))

            for line_rect in line_list:
                screen.blit(b_block, line_rect)
                rect_list.append(line_rect)

            line_list.clear()


        if self.shape == 'square':
            cf = self.c_class
            rf = self.r_class

            square_list.append(y_block.get_rect(topleft=(cf * 40, rf * 40)))
            square_list.append(y_block.get_rect(topleft=((cf + 1) * 40, rf * 40)))
            square_list.append(y_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            square_list.append(y_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))

            for square_rect in square_list:
                screen.blit(y_block, square_rect)
                rect_list.append(square_rect)

            square_list.clear()


        if self.shape == 'red_s':
            cf = self.c_class
            rf = self.r_class

            red_s_list.append(r_block.get_rect(topleft=(cf * 40, rf * 40)))
            red_s_list.append(r_block.get_rect(topleft=((cf + 1) * 40, rf * 40)))
            red_s_list.append(r_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            red_s_list.append(r_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))

            for red_s_rect in red_s_list:
                screen.blit(r_block, red_s_rect)
                rect_list.append(red_s_rect)

            red_s_list.clear()


        if self.shape == 'green_s':
            cf = self.c_class
            rf = self.r_class

            green_s_list.append(g_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            green_s_list.append(g_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            green_s_list.append(g_block.get_rect(topleft=((cf + 1) * 40, rf * 40)))
            green_s_list.append(g_block.get_rect(topleft=((cf + 2) * 40, rf * 40)))

            for green_s_rect in green_s_list:
                screen.blit(g_block, green_s_rect)
                rect_list.append(green_s_rect)

            green_s_list.clear()


        if self.shape == 'T':
            cf = self.c_class
            rf = self.r_class

            T_list.append(p_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
            T_list.append(p_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
            T_list.append(p_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))
            T_list.append(p_block.get_rect(topleft=((cf + 1) * 40, rf * 40)))

            for T_rect in T_list:
                screen.blit(p_block, T_rect)
                rect_list.append(T_rect)

            T_list.clear()

        
        #stop gravity
        if self.r_class <= 17:
            appgravity = True

        else:
            appgravity = False



        r_list.clear()
        c_list.clear()
        for row in row_grid_list:
            for collumn in column_grid_list:
                if row == self.r_class and collumn == self.c_class:
                    r_list.append(row)
                    c_list.append(collumn)
                if row == self.r_class + 1 and collumn == self.c_class:
                    r_list.append(row)
                    c_list.append(collumn)
                if row == self.r_class + 1 and collumn == self.c_class + 1:
                    r_list.append(row)
                    c_list.append(collumn)
                if row == self.r_class + 1 and collumn == self.c_class + 2:
                    r_list.append(row)
                    c_list.append(collumn)

        # for ground_row in r_ground_list:
        # for ground_column in c_ground_list:

        for i in range(len(r_ground_list) - 1):
            # for column in c_ground_list:
            for j in range(len(r_list) - 1):
                # for c in c_list:
                if r_ground_list[i] - 1 == r_list[j] and c_ground_list[i] == c_list[j]:
                    appgravity = False
                    # r_ground_list.extend(r_list)
                    # c_ground_list.extend(c_list)
                    print("collision")
                    # r_list.clear()
                    # c_list.clear()
        if appgravity == False:
            r_ground_list.extend(r_list)
            c_ground_list.extend(c_list)
            r_list.clear()
            c_list.clear()


def left_L(self, cf, rf):
    global gravity
    Left_L_list.append(b_block.get_rect(topleft=(cf * 40, rf * 40)))
    Left_L_list.append(b_block.get_rect(topleft=(cf * 40, (rf + 1) * 40)))
    Left_L_list.append(b_block.get_rect(topleft=((cf + 1) * 40, (rf + 1) * 40)))
    Left_L_list.append(b_block.get_rect(topleft=((cf + 2) * 40, (rf + 1) * 40)))
    for blu_rect in Left_L_list:
        screen.blit(b_block, blu_rect)
        rect_list.append(blu_rect)
    Left_L_list.clear()
    pass


def left_L_90(self, cf, rf):
    Left_L_list.append(b_block.get_rect(topleft=(cf, rf + 80)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf + 80)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf + 40)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf)))
    for blu_rect in Left_L_list:
        screen.blit(b_block, blu_rect)
        rect_list.append(blu_rect)
    Left_L_list.clear()

def left_L_270(self, cf, rf):
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf + 80)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf + 40)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 80, rf)))
    for blu_rect in Left_L_list:
        screen.blit(b_block, blu_rect)
        rect_list.append(blu_rect)
    Left_L_list.clear()

def left_L_180(self, cf, rf):
    Left_L_list.append(b_block.get_rect(topleft=(cf, rf)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 40, rf)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 80, rf)))
    Left_L_list.append(b_block.get_rect(topleft=(cf + 80, rf + 40)))
    for blu_rect in Left_L_list:
        screen.blit(b_block, blu_rect)
        rect_list.append(blu_rect)
    Left_L_list.clear()

def line(self, cf, rf):
    line_list.append(b_block.get_rect(topleft=(cf, rf + 40)))
    line_list.append(b_block.get_rect(topleft=(cf + 40, rf + 40)))
    line_list.append(b_block.get_rect(topleft=(cf + 80, rf + 40)))
    line_list.append(b_block.get_rect(topleft=(cf + 120, rf + 40)))
    for line_rect in line_list:
        screen.blit(b_block, line_rect)
        rect_list.append(line_rect)
    line_list.clear()

def line_90(self, cf, rf):
    line_list.append(b_block.get_rect(topleft=(cf + 80, rf)))
    line_list.append(b_block.get_rect(topleft=(cf + 80, rf + 40)))
    line_list.append(b_block.get_rect(topleft=(cf + 80, rf + 80)))
    line_list.append(b_block.get_rect(topleft=(cf + 80, rf + 120)))
    for line_rect in line_list:
        screen.blit(b_block, line_rect)
        rect_list.append(line_rect)
    line_list.clear()

def line_270(self, cf, rf):
    line_list.append(b_block.get_rect(topleft=(cf + 40, rf)))
    line_list.append(b_block.get_rect(topleft=(cf + 40, rf + 40)))
    line_list.append(b_block.get_rect(topleft=(cf + 40, rf + 80)))
    line_list.append(b_block.get_rect(topleft=(cf + 40, rf + 120)))
    for line_rect in line_list:
        screen.blit(b_block, line_rect)
        rect_list.append(line_rect)
    line_list.clear()


pygame.init()
screen = pygame.display.set_mode((578, 800))
clock = pygame.time.Clock
running = True

new_square = True
bg_surf = pygame.image.load('tetris/Tetris-main/Tetris-main/background.png')

o_block = pygame.image.load('tetris/Tetris-main/Tetris-main/assets/sprites/0.png')
o_block = pygame.transform.scale(o_block, (40, 40))
o_rect = o_block.get_rect(topleft=(1, 100))
Right_L_list = []

y_block = pygame.image.load('tetris/Tetris-main/Tetris-main/assets/sprites/1.png')
y_block = pygame.transform.scale(y_block, (40, 40))
y_rect = y_block.get_rect(topleft=(1, 100))
square_list = []

b_block = pygame.image.load('tetris/Tetris-main/Tetris-main/assets/sprites/4.png')
b_block = pygame.transform.scale(b_block, (40, 40))
b_rect = b_block.get_rect(topleft=(1, 100))
line_b_rect = b_block.get_rect(topleft=(1, 100))
Left_L_list = []
line_list = []

r_block = pygame.image.load('tetris/Tetris-main/Tetris-main/assets/sprites/2.png')
r_block = pygame.transform.scale(r_block, (40, 40))
r_rect = r_block.get_rect(topleft=(1, 100))
red_s_list = []

g_block = pygame.image.load('tetris/Tetris-main/Tetris-main/assets/sprites/5.png')
g_block = pygame.transform.scale(g_block, (40, 40))
g_rect = g_block.get_rect(topleft=(1, 100))
green_s_list = []

p_block = pygame.image.load('tetris/Tetris-main/Tetris-main/assets/sprites/3.png')
p_block = pygame.transform.scale(p_block, (40, 40))
p_rect = p_block.get_rect(topleft=(1, 100))
T_list = []

r_ground_list = []
c_ground_list = []

gravity = 5

r = 0
c = 0
r_list = []
c_list = []
r_and_c = []
appgravity = True
appended = True
collided_row_num = 0
collided_column_num = 0

bg_rect = bg_surf.get_rect(topleft=(0, 0))

x = 1
y = 100

obstacle_list = []
obstacle_rect_list = []
left_l_shape = Shape('left_L_shape', c, r)
new_instance = Shape('left_L_shape', c, r)
obstacle_list.append(left_l_shape)
obstacle_rect_list.append(b_rect)
collided_list = []
collided_rect_list_x = []
collided_rect_list_y = []
n = 1
coli_x = 1
coli_y = 100
rect_list = []
iscollided = False
hit_ground = False
row_grid_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
column_grid_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

collided_row_list = []
collided_column_list = []

loop = True
grav_timer = pygame.USEREVENT+1
pygame.time.set_timer(grav_timer,1000)

shapes = ["left_l_shape","line"]


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            c += 1


        if appgravity and event.type == grav_timer:
            r += 1
        else:
            r = 0
            appgravity = True
    screen.blit(bg_surf, bg_rect)

    left_l_shape = Shape("left_L_shape", r, c)
    Shape.draw(left_l_shape)

    for i in range(len(r_ground_list) - 1):
        rect = p_block.get_rect(topleft=(c_ground_list[i] * 40, r_ground_list[i] * 40))
        screen.blit(p_block, rect)

    pygame.display.update()
clock.tick(60)
