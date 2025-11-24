import pygame
import random


def pipe_movement(pipe_list):
    global game_active
    if pipe_list:
        for pipe_rect in pipe_list:
            pipe_rect.x -= int(speed_number)
            screen.blit(pipe_surf, pipe_rect)
            if bird_rect.colliderect(pipe_rect):
                die_sound.play()
                game_active = False
        return pipe_list
    else:
        return []


def inverted_movement(inverted_list):
    global game_active
    if inverted_list:
        for inverted_rect in inverted_list:
            inverted_rect.x -= int(speed_number)
            screen.blit(inverted_pipe, inverted_rect)
            if bird_rect.colliderect(inverted_rect):
                die_sound.play()
                game_active = False
        return inverted_list
    else:
        return []


def bird_animation():
    bird_list = [bird_up, bird, bird_down]
    choice = random.choice(bird_list)
    screen.blit(choice, bird_rect)


pygame.init()
screen = pygame.display.set_mode((288, 512))
pygame.display.set_caption('Flappy Bird')

clock = pygame.time.Clock
running = True
score = 0
day_surf = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/background-day.png')
base_surf = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/base.png')
pipe_surf = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/pipe-green.png')
inverted_pipe = pygame.transform.rotate(pipe_surf, 180)
bird = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/yellowbird-midflap.png')
bird_down = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/yellowbird-downflap.png')
bird_up = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/yellowbird-upflap.png')
icon = pygame.image.load('Flappy Bird/flappy-bird-assets-master/favicon.ico')
bird_rect = bird.get_rect(midbottom=(50, 256))
pipe_rect = pipe_surf.get_rect(midbottom=(400, 300))
message = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/message.png')
message_rect = message.get_rect(center=(144, 256))
font = pygame.font.Font('Flappy Bird/flappy-bird-assets-master/font/Pixeltype.ttf', 50)
score_msg = font.render(str(int(score)), False, 'white')
score_rect = score_msg.get_rect(center=(144, 470))
game_over_msg = pygame.image.load('Flappy Bird/flappy-bird-assets-master/sprites/gameover.png').convert_alpha()
game_over_rect = game_over_msg.get_rect(center=(150, 150))
pygame.display.set_icon(icon)

in_pipe_y = 600
pipe_y = 300
bird_y = 256
bird_gravity = 0
pipe_timer = pygame.USEREVENT + 1
pygame.time.set_timer(pipe_timer, 1700)

pipe_list = []
inverted_list = []
game_start = False
o_grav = False
game_active = 1
screen.blit(day_surf, (0, 0))
screen.blit(message, message_rect)

speed_number = random.randint(0, 1)
die_sound = pygame.mixer.Sound('Flappy Bird/flappy-bird-assets-master/audio/die.wav')
jump_sound = pygame.mixer.Sound('Flappy Bird/flappy-bird-assets-master/audio/wing.wav')
bg_music = pygame.mixer.Sound('Flappy Bird/flappy-bird-assets-master/audio/retro-city-14099.mp3')
jump_sound.set_volume(0.2)
die_sound.set_volume(0.3)
bg_music.set_volume(0.3)
bg_music.play(loops=-1)
with open('Flappy Bird/highscore.txt','r') as scorefile:
    high_score = scorefile.read()

highscore_msg = font.render(str((round(float(high_score)))), False, 'white')
highscore_rect = highscore_msg.get_rect(center=(144, 470))
screen.blit(highscore_msg,highscore_rect)
while running:
    if game_start == False:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                game_start = True
                start_time = pygame.time.get_ticks()

    if game_start:
        if game_active == 1:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pipe_timer:
                    pipe_list.append(pipe_surf.get_rect(bottomright=(400, pipe_y)))
                    inverted_list.append(inverted_pipe.get_rect(bottomright=(400, in_pipe_y)))
                if event.type == pygame.MOUSEBUTTONDOWN:
                    jump_sound.play()
                    if bird_y > 0:
                        bird_gravity -= 1.69
                        bird_y += bird_gravity
            current_time = pygame.time.get_ticks()
            score = int(current_time - start_time) / 1000

            if bird_y >= 370:
                o_grav = True
            if bird_y < 370:
                o_grav = False
            if o_grav == False:
                bird_gravity += 0.01
                bird_y += bird_gravity
            if bird_y < 0:
                bird_y = 0

            if o_grav:
                bird_gravity = 0
                bird_y += bird_gravity

            screen.blit(day_surf, (0, 0))
            pipe_list = pipe_movement(pipe_list)
            inverted_movement(inverted_list)
            screen.blit(base_surf, (0, 400))

            in_pipe_y = random.randint(100, 300)
            pipe_y = in_pipe_y + 420

            bird_animation()
            bird_rect = bird.get_rect(bottomright=(50, 256))
            bird_rect.y = bird_y

            speed_number = random.choice([0, 0.4, 1])
            score_msg = font.render(str(int(score)), False, 'black')
            screen.blit(score_msg, score_rect)
        else:
            if score > float(high_score):
                with open('highscore.txt','w') as scorefile:
                    scorefile.write(str(score))
                with open('highscore.txt', 'r') as scorefile:
                    high_score = float(scorefile.read())
            screen.blit(game_over_msg, game_over_rect)
            over_time = pygame.time.get_ticks()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    game_active = 1
                    pygame.event.clear()
                    pipe_list.clear()
                    inverted_list.clear()
                    start_time = over_time

    pygame.display.update()
clock.tick(120)